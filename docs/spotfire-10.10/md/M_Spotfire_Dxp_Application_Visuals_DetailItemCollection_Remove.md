# DetailItemCollectionRemove Method

| DetailItemCollectionRemove Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Removes the specified item from the collection.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DetailItemCollection Class](T_Spotfire_Dxp_Application_Visuals_DetailItemCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)