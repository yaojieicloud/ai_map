# Projection Constructor (String)

| Projection Constructor (String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[Projection](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)class.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Projection( string identifier )
```

##### Parameters
identifierType:SystemStringThe projection identifier, EPSG code on the form "EPSG:1234". Any whitespace is removed from both ends of the string.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifidentifieris null. |
| ArgumentException | Thrown ifidentifieris an unsupported EPSG code. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Projection Class](T_Spotfire_Dxp_Application_Visuals_Maps_Projection.md)Projection Overload[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)