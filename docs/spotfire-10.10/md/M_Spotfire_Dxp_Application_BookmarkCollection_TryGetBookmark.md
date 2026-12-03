# BookmarkCollectionTryGetBookmark Method

| BookmarkCollectionTryGetBookmark Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a bookmark specified by its id.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[BookmarkCollection Class](T_Spotfire_Dxp_Application_BookmarkCollection.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)