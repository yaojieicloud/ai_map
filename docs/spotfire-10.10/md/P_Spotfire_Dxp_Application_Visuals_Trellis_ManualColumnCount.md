# TrellisManualColumnCount Property

| TrellisManualColumnCount Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the number of trellis columns to display.

            Note that this property is only used when[TrellisMode](P_Spotfire_Dxp_Application_Visuals_Trellis_TrellisMode.md)is[Panels](T_Spotfire_Dxp_Application_Visuals_TrellisMode.md)and[ManualLayout](P_Spotfire_Dxp_Application_Visuals_Trellis_ManualLayout.md)istrue.

            Setting this property will also set[ManualLayout](P_Spotfire_Dxp_Application_Visuals_Trellis_ManualLayout.md)totrue.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public int ManualColumnCount { get; set; }
```

##### Property Value
Type:Int32The manual column count.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Trellis Class](T_Spotfire_Dxp_Application_Visuals_Trellis.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)