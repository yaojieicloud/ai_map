# CameraUpDirection Property

| CameraUpDirection Property | Spotfire 15.1 API Reference |
| --- | --- |
Sets or gets the up direction.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Camera Class](T_Spotfire_Dxp_Application_Visuals_Camera.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)