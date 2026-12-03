# KpiCollectionRemove Method

| KpiCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the first occurrence of the specified item from the KPI collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( KpiContent item )
```

##### Parameters
itemType:[Spotfire.Dxp.Application.VisualsKpiContent](T_Spotfire_Dxp_Application_Visuals_KpiContent.md)The item to remove.
##### Return Value
Type:Booleantrue ifitemwas removed;

            otherwise, false. This method also returns false ifitemwas not found.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[KpiCollection Class](T_Spotfire_Dxp_Application_Visuals_KpiCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)