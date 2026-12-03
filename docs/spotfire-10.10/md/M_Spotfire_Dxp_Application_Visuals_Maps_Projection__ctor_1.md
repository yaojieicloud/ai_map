# Projection Constructor (String, String, String)

| Projection Constructor (String, String, String) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[Projection](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)class as a custom defined projection.
            This type of projection can be generated from imported GeoTIFF image files or from imported Shape files or they can be added by users.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Projection( string identifier, string proj4Definition, string displayName )
```

##### Parameters
identifierType:SystemStringThe projection identifier, EPSG code on the form "EPSG:1234". Any whitespace is removed from both ends of the string.proj4DefinitionType:SystemStringThe projection PROJ4 definition.displayNameType:SystemStringThe projection display name.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifidentifieris null or empty. |
| ArgumentNullException | Thrown ifproj4Definitionis null or empty. |
| ArgumentNullException | Thrown ifdisplayNameis null empty. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8
## See Also

---

##### Reference
[Projection Class](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)Projection Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)