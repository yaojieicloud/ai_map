# KpiCollectionRemove Method

| KpiCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the first occurrence of the specified item from the KPI collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[KpiCollection Class](T_Spotfire_Dxp_Application_Visuals_KpiCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)