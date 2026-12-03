# DetailItemCollectionItem Property

| DetailItemCollectionItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the[DetailItem](T_Spotfire_Dxp_Application_Visuals_DetailItem.md)at the specified index.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DetailItem this[ int index ] { get; }
```

##### Parameters
indexType:SystemInt32
##### Property Value
Type:[DetailItem](T_Spotfire_Dxp_Application_Visuals_DetailItem.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentOutOfRangeException | The index value is less than zero or is greater than or equal to the number of items in the collection. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DetailItemCollection Class](T_Spotfire_Dxp_Application_Visuals_DetailItemCollection.md)[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)