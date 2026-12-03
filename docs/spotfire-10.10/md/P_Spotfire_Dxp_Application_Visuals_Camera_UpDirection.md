# CameraUpDirection Property

| CameraUpDirection Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets or gets the up direction.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Tuple3D UpDirection { get; set; }
```

##### Property Value
Type:[Tuple3D](T_Spotfire_Dxp_Application_Visuals_Tuple3D.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If set to a tuple representing a vector with zero length. |

## Remarks

---
This vector does not need to be perpendicular to the direction of the camera, but the two vectors must not coincide.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Camera Class](T_Spotfire_Dxp_Application_Visuals_Camera.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)