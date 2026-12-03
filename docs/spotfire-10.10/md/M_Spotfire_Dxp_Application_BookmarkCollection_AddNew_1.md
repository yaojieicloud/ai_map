# BookmarkCollectionAddNew Method (String, BookmarkComponentFlags, String)

| BookmarkCollectionAddNew Method (String, BookmarkComponentFlags, String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |

Note: This API is now obsolete.
Adds a new bookmark with the specified components to the specified folder.

            If the folder does not exist, it is created.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use AnalyticItems.BookmarkManager.AddNew instead.")] public Bookmark AddNew( string title, BookmarkComponentFlags componentFlags, string folderTitle )
```

##### Parameters
titleType:SystemStringThe bookmark title.componentFlagsType:[Spotfire.Dxp.ApplicationBookmarkComponentFlags](T_Spotfire_Dxp_Application_BookmarkComponentFlags.md)Any combination of[BookmarkComponentFlags](T_Spotfire_Dxp_Application_BookmarkComponentFlags.md),

            specifying the components to use when capturing the bookmark.folderTitleType:SystemStringThe title of the folder to put the bookmark in.
##### Return Value
Type:[Bookmark](T_Spotfire_Dxp_Application_Bookmark.md)The new bookmark.
## Version Information

---

##### 
Obsolete (compiler warning) in 10.10Obsolete (compiler warning) in 10.9Obsolete (compiler warning) in 10.8Obsolete (compiler warning) in 10.7Obsolete (compiler warning) in 10.6Obsolete (compiler warning) in 10.5Obsolete (compiler warning) in 10.4Obsolete (compiler warning) in 10.3Obsolete (compiler warning) in 10.2Obsolete (compiler warning) in 10.1Obsolete (compiler warning) in 10.0Obsolete (compiler warning) in 7.14Obsolete (compiler warning) in 7.13Obsolete (compiler warning) in 7.12Obsolete (compiler warning) in 7.11
## See Also

---

##### Reference
[BookmarkCollection Class](T_Spotfire_Dxp_Application_BookmarkCollection.md)AddNew Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)