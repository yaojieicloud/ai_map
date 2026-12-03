# BookmarkCollectionTryGetBookmark Method

| BookmarkCollectionTryGetBookmark Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a bookmark specified by its id.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool TryGetBookmark( Guid id, out Bookmark bookmark )
```

##### Parameters
idType:SystemGuidThe id.bookmarkType:[Spotfire.Dxp.ApplicationBookmark](T_Spotfire_Dxp_Application_Bookmark.md)The bookmark.
##### Return Value
Type:Booleantrueif the bookmark was found, otherwisefalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[BookmarkCollection Class](T_Spotfire_Dxp_Application_BookmarkCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)