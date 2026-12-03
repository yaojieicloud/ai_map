# BookmarkCollectionTryGetBookmark Method

| BookmarkCollectionTryGetBookmark Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a bookmark specified by its id.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[BookmarkCollection Class](T_Spotfire_Dxp_Application_BookmarkCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)