# CameraUpDirection Property

| CameraUpDirection Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets or gets the up direction.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Camera Class](T_Spotfire_Dxp_Application_Visuals_Camera.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)