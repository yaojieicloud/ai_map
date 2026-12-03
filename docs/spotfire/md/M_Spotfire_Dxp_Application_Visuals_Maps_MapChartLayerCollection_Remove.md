# MapChartLayerCollectionRemove Method

| MapChartLayerCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the first occurrence of the specified layer from this instance.Namespace:[Spotfire.Dxp.Application.Visuals.Maps](N_Spotfire_Dxp_Application_Visuals_Maps.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( MapChartLayer item )
```

##### Parameters
itemType:[Spotfire.Dxp.Application.Visuals.MapsMapChartLayer](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayer.md)The item to remove.
##### Return Value
Type:Booleantrue ifitemwas removed;

            otherwise, false. This method also returns false ifitemis not found.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown ifitemisnull. |
| ArgumentException | Thrown ifitemis not contained in this collection. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[MapChartLayerCollection Class](T_Spotfire_Dxp_Application_Visuals_Maps_MapChartLayerCollection.md)[Spotfire.Dxp.Application.Visuals.Maps Namespace](N_Spotfire_Dxp_Application_Visuals_Maps.md)