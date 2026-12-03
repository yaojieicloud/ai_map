# BookmarkLinks Class

| BookmarkLinks Class | Spotfire 15.1 API Reference |
| --- | --- |
Declares methods for retrieving links of different types 
            for a bookmark.
            If the resulting link should contain the[path](P_Spotfire_Dxp_Framework_Library_LibraryLinksOption_Path.md)to the analysis
            useUri.AbsoluteUrion the resulting uri for a correct string representation for http or https 
            related links in order to comply with different browsers and systems andUri.ToString()for Spotfire uri. 
            SeeRFC 3986and related discussions.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.AnalyticItemsBookmarkLinksNamespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class BookmarkLinks
```

The BookmarkLinks type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetRedirectUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetRedirectUri.md) | Tries to get a uri for a Spotfire Server redirect page of the specified bookmark, which should be accessed through http or https. |
|   | [TryGetUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetUri.md) | Tries to get a uri for a Spotfire analysis of the specified bookmark, which should be access through the TIBCOSpotfire protocol. |
|   | [TryGetWebPlayerRedirectUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetWebPlayerRedirectUri.md) | Tries to get a uri for a Spotfire Web Player Server redirect page of the specified bookmark, which should be accessed through http or https. |
|   | [TryGetWebPlayerUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetWebPlayerUri.md) | Tries to get a uri for a Spotfire Web Player analysis with the specified bookmark, which should be accessed through http or https. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)