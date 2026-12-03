# Projection Constructor (String, String, String)

| Projection Constructor (String, String, String) | Spotfire 15.1 API Reference |
| --- | --- |
Initializes a new instance of the[Projection](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)class as a custom defined projection.
            This type of projection can be generated from imported GeoTIFF image files or from imported Shape files or they can be added by users.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Projection( string identifier, string proj4Definition, string displayName )
```

##### Parameters
identifierType:SystemStringThe projection identifier, either an EPSG code on the form "EPSG:1234" or "CustomIdentifierPrefix:ID"
            when referring to an imported coordinate reference system with id 'ID'.
            Any whitespace is removed from both ends of the string.proj4DefinitionType:SystemStringThe projection PROJ4 definition.displayNameType:SystemStringThe projection display name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifidentifieris null or empty. |
| ArgumentNullException | Thrown ifproj4Definitionis null or empty. |
| ArgumentNullException | Thrown ifdisplayNameis null empty. |
| ArgumentException | Thrown ifidentifieris an unsupported EPSG code or does not start with CustomIdentifierPrefix. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Projection Class](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)Projection Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)