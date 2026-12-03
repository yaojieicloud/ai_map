# BasemapLayerNotchScaleFactor Property

| BasemapLayerNotchScaleFactor Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the notch scale factor which determines how much the notch should be scaled on screen.

            Typically, the notch is very small compared to the wafer and can be hard to see, so this scale factor can be used to make it more visible.

            The default value is 2, which exaggerates the size of the notch on screen. The valid range is [0, 10].Namespace:[Spotfire.Dxp.Application.Visuals.WaferMap](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public float NotchScaleFactor { get; set; }
```

##### Property Value
Type:Single
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | Thrown when the value is outside the range [0, 10]. |

## Version Information

---

##### 
Supported in: 15.1
## See Also

---

##### Reference
[BasemapLayer Class](T_Spotfire_Dxp_Application_Visuals_WaferMap_BasemapLayer.md)[Spotfire.Dxp.Application.Visuals.WaferMap Namespace](N_Spotfire_Dxp_Application_Visuals_WaferMap.md)