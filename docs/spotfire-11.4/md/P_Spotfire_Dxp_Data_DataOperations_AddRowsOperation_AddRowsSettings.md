# AddRowsOperationAddRowsSettings Property

| AddRowsOperationAddRowsSettings Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)used to add rows.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public AddRowsSettings AddRowsSettings { get; set; }
```

##### Property Value
Type:[AddRowsSettings](T_Spotfire_Dxp_Data_AddRowsSettings.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if changing the settings is not possible. |

## Remarks

---
Before using the set accessor, validate that[CanSetAddRowsSettings](M_Spotfire_Dxp_Data_DataOperations_AddRowsOperation_CanSetAddRowsSettings.md)istrue.
The data operation will be refreshed synchronously.

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddRowsOperation Class](T_Spotfire_Dxp_Data_DataOperations_AddRowsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)