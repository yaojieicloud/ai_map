# AddColumnsOperationAddColumnsSettings Property

| AddColumnsOperationAddColumnsSettings Property | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Gets or sets the[AddColumnsSettings](T_Spotfire_Dxp_Data_AddColumnsSettings.md)used to add columns.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddColumnsOperation Class](T_Spotfire_Dxp_Data_DataOperations_AddColumnsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)