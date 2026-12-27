# Compatibility with installed Vita clients

The website source remains **WolffsRoom/WolffsRoom.github.io**. Clients through
Wolff’s Store v1.3.35 contain the old `/WolffsRoomSite/` URL. The website build
mirrors all four Store catalogs and their `store/` artwork under that path.
These are byte-identical JSON/image files, not an HTML redirect.

Version 1.3.34 downloads the catalog before checking the WolffsStore GitHub
release. Keeping this path reachable allows its existing updater to discover
v1.3.36. The new app uses `https://wolffsroom.store/` directly.

Keep the bridge for users who have not updated yet. Renaming the source
repository does not change the independent WolffsStore release repository.
