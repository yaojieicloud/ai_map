# LibraryLinks Class

| LibraryLinks Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Declares methods for retrieving links of different types 
            for a library item. 
            If the resulting link should contain the[path](P_Spotfire_Dxp_Framework_Library_LibraryLinksOption_Path.md)to the library item 
            useUri.AbsoluteUrion the resulting uri for a correct string representation for http or https 
            related links in order to comply with different browsers and systems andUri.ToString()for TIBCO Spotfire uri. 
            SeeRFC 3986and related discussions.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Framework.LibraryLibraryLinksNamespace:[Spotfire.Dxp.Framework.Library](N_Spotfire_Dxp_Framework_Library.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class LibraryLinks
```

The LibraryLinks type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetRedirectUri](M_Spotfire_Dxp_Framework_Library_LibraryLinks_TryGetRedirectUri.md) | Tries to get a uri for a TIBCO Spotfire Server redirect page of the specified library item, which should be accessed through http or https. |
|   | [TryGetUri](M_Spotfire_Dxp_Framework_Library_LibraryLinks_TryGetUri.md) | Tries to get a uri for a TIBCO Spotfire analysis of the specified library item. The uri returned uses the TIBCOSpotfire protocol. |
|   | [TryGetWebPlayerRedirectUri](M_Spotfire_Dxp_Framework_Library_LibraryLinks_TryGetWebPlayerRedirectUri.md) | Tries to get a uri for a TIBCO Spotfire Web Player Server redirect page of the specified library item, which should be accessed through http or https. |
|   | [TryGetWebPlayerUri](M_Spotfire_Dxp_Framework_Library_LibraryLinks_TryGetWebPlayerUri.md) | Tries to get a uri for a TIBCO Spotfire Web Player analysis with the specified library item, which should be accessed through http or https. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Library Namespace](N_Spotfire_Dxp_Framework_Library.md)