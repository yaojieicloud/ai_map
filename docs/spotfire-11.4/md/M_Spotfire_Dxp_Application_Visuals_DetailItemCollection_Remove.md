# DetailItemCollectionRemove Method

| DetailItemCollectionRemove Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Removes the specified item from the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DetailItemCollection Class](T_Spotfire_Dxp_Application_Visuals_DetailItemCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)