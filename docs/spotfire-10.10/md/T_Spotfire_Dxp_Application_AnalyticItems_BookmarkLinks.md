# BookmarkLinks Class

| BookmarkLinks Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Declares methods for retrieving links of different types 
            for a bookmark.
            If the resulting link should contain the[path](P_Spotfire_Dxp_Framework_Library_LibraryLinksOption_Path.md)to the analysis
            useUri.AbsoluteUrion the resulting uri for a correct string representation for http or https 
            related links in order to comply with different browsers and systems andUri.ToString()for TIBCO Spotfire uri. 
            SeeRFC 3986and related discussions.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.AnalyticItemsBookmarkLinksNamespace:[Spotfire.Dxp.Application.AnalyticItems](N_Spotfire_Dxp_Application_AnalyticItems.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetRedirectUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetRedirectUri.md) | Tries to get a uri for a TIBCO Spotfire Server redirect page of the specified bookmark, which should be accessed through http or https. |
|   | [TryGetUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetUri.md) | Tries to get a uri for a TIBCO Spotfire analysis of the specified bookmark, which should be access through the TIBCOSpotfire protocol. |
|   | [TryGetWebPlayerRedirectUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetWebPlayerRedirectUri.md) | Tries to get a uri for a TIBCO Spotfire Web Player Server redirect page of the specified bookmark, which should be accessed through http or https. |
|   | [TryGetWebPlayerUri](M_Spotfire_Dxp_Application_AnalyticItems_BookmarkLinks_TryGetWebPlayerUri.md) | Tries to get a uri for a TIBCO Spotfire Web Player analysis with the specified bookmark, which should be accessed through http or https. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.AnalyticItems Namespace](N_Spotfire_Dxp_Application_AnalyticItems.md)