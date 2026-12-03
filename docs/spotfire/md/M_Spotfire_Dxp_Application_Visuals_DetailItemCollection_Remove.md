# DetailItemCollectionRemove Method

| DetailItemCollectionRemove Method | Spotfire 15.1 API Reference |
| --- | --- |
Removes the specified item from the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool Remove( DetailItem item )
```

##### Parameters
itemType:[Spotfire.Dxp.Application.VisualsDetailItem](T_Spotfire_Dxp_Application_Visuals_DetailItem.md)The item.
##### Return Value
Type:BooleanTrue if the item was succesfully removed. False if the item could not be removed or

            if it could not be found in the collection
## Remarks

---
Only user defined items ([ExpressionDetailItem](T_Spotfire_Dxp_Application_Visuals_ExpressionDetailItem.md)) can bed added and removed.

            The default items supplied by the owning plot cannot be removed, and hence return false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DetailItemCollection Class](T_Spotfire_Dxp_Application_Visuals_DetailItemCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)