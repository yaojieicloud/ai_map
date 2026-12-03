# AddColumnsOperationAddColumnsSettings Property

| AddColumnsOperationAddColumnsSettings Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)used to add columns.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public AddColumnsSettings AddColumnsSettings { get; set; }
```

##### Property Value
Type:[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if changing the settings is not possible. |

## Remarks

---
Before using the set accessor, validate that[CanSetAddColumnsSettings](M_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation_CanSetAddColumnsSettings.md)istrue.
The data operation will be refreshed synchronously.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddColumnsOperation Class](T_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)