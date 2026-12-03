# ReferenceLayerDataApplyParentDataLimiting Property

| ReferenceLayerDataApplyParentDataLimiting Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets a value indicating whether the layer shall use the data limitation of the parent visualization.

            If true, all limiting markings and filterings of the parent are applied as limiting for the layer, in addition

            to any other limiting specified by the layers itself. The limiting where clause of the parent,

            if any, is applied if the layer uses the same data table as the parent.Namespace:[Spotfire.Dxp.Application.Visuals.ReferenceElements](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool ApplyParentDataLimiting { get; set; }
```

##### Property Value
Type:Boolean
## Version Information

---

##### 
Supported in: 15.1, 15.0
## See Also

---

##### Reference
[ReferenceLayerData Class](T_Spotfire_Dxp_Application_Visuals_ReferenceElements_ReferenceLayerData.md)[Spotfire.Dxp.Application.Visuals.ReferenceElements Namespace](N_Spotfire_Dxp_Application_Visuals_ReferenceElements.md)