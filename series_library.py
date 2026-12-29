"""
The folders of the series that are already on the disk, apart from the bot so
it can be tested alone.

The manager only knows of the torrents it still has: once they are removed, a
series that has been in the library for years looks new. With the library
mounted in the container of the bot, under the same path the manager uses, its
folders are listed here. Nothing is ever written, and a folder that cannot be
read (not mounted, the usual case) only means that nothing is known of it.
"""

import difflib
import os
import re
import threading
import time

from logger import debug
from name_parser import comparable_text, series_identity

CACHE_SECONDS = 120  # A burst of torrents must not list the disk once for each

# Only a folder that says nothing but the season. 'Show.S02.1080p.WEB-GROUP' is
# what a torrent brought, not a place for the next season
_SEASON_FOLDER = re.compile(r'(?:season|temporada|s|t)[ ._-]*(\d{1,3})', re.IGNORECASE)
_HIDDEN = (".", "@", "#")  # Also what a NAS keeps for itself: @eaDir, #recycle

# How alike two titles have to be to ask whether they are the same series. Tuned
# with real ones: a typo passes (Severence, 0.89), the sister series do not (Law
# & Order SVU, 0.84). Two series one letter apart do pass, so it is only asked
SIMILAR_RATIO = 0.86
_ARTICLES = {"the", "a", "an", "el", "la", "los", "las"}
_CONJUNCTIONS = {"and", "y"}  # '&' is no word already
_COUNTRIES = {"us", "uk"}

_cache = {}  # path -> (when, names)
_lock = threading.Lock()


def _subfolders(path):
	"""The names of the folders inside path, sorted, None when it cannot be
	read. Download Station writes its folders without the leading slash:
	never taken as relative to where the bot runs"""
	path = "/" + (path or "").strip().strip("/")
	if path == "/":
		# The root of the container is no library
		return None
	try:
		with os.scandir(path) as entries:
			return sorted(e.name for e in entries if not e.name.startswith(_HIDDEN) and e.is_dir())
	except (OSError, ValueError) as e:
		debug(f"Cannot look for series folders in {path}: {e}")
		return None


def show_folders(path):
	"""The names of the folders of series inside path, None when it cannot be
	read. The ones named as a release are left out: they are the content of a
	torrent"""
	now = time.monotonic()
	with _lock:
		cached = _cache.get(path)
		if cached and now - cached[0] < CACHE_SECONDS:
			return cached[1]
	names = _subfolders(path)
	if names is None:
		# Not remembered: it counts as soon as it can be read
		return None
	names = [name for name in names if series_identity(name) is None]
	with _lock:
		_cache[path] = (now, names)
	return names


def season_folder(paths, season):
	"""The name of the folder of season inside the folder of a series, which
	may be on several disks (paths). When that season has none yet, the one of
	another season, that tells how they are named. None without any"""
	found = {}
	for path in paths:
		for name in _subfolders(path) or []:
			match = _SEASON_FOLDER.fullmatch(name)
			if match:
				found[name] = int(match.group(1))
	# Sorted, 'Season 01' goes before 'Season 10', which does not show that
	# the numbers are padded
	names = sorted(found)
	return next((name for name in names if found[name] == season), names[0] if names else None)


def _bare_title(title):
	"""A title without what each release writes its own way: accents, signs,
	spaces, the article it starts with and the country it ends with. Whatever
	is all there is of it stays: 'Us' is a title too"""
	words = [word for word in comparable_text(title).split() if word not in _CONJUNCTIONS]
	if len(words) > 1 and words[0] in _ARTICLES:
		words = words[1:]
	if len(words) > 1 and words[-1] in _COUNTRIES:
		words = words[:-1]
	return "".join(words)


def similar_shows(identity, names):
	"""The ones among names (folders of series) that may be the series of
	identity (see series_identity) written another way, the most alike first.
	The same title of another year is one of them; one only alike is not, with
	two different years, nor with other numbers in it"""
	title = _bare_title(identity["title"])
	if not title:
		return []
	found = []
	for name in names:
		# Read as the name of an episode, which is what tells its title and year
		show = series_identity(f"{name} S01E01")
		if show is None:
			continue
		other = _bare_title(show["title"])
		other_year = bool(identity["year"] and show["year"] and identity["year"] != show["year"])
		if other != title and (other_year or re.findall(r"\d+", other) != re.findall(r"\d+", title)):
			continue
		ratio = difflib.SequenceMatcher(None, title, other, autojunk=False).ratio()
		if ratio >= SIMILAR_RATIO:
			# With the same bare title, the one of its country goes first
			whole = difflib.SequenceMatcher(None, identity["key"], show["key"], autojunk=False).ratio()
			found.append((-ratio, other_year, -whole, name))
	return [entry[-1] for entry in sorted(found)]


def clear_cache():
	with _lock:
		_cache.clear()
