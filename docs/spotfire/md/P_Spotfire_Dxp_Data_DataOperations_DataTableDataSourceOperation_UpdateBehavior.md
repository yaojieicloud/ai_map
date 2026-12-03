# DataTableDataSourceOperationUpdateBehavior Property

| DataTableDataSourceOperationUpdateBehavior Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the[DataTableDataSourceUpdateBehavior](T_Spotfire_Dxp_Data_Import_DataTableDataSourceUpdateBehavior.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public DataTableDataSourceUpdateBehavior UpdateBehavior { get; set; }
```

##### Property Value
Type:[DataTableDataSourceUpdateBehavior](T_Spotfire_Dxp_Data_Import_DataTableDataSourceUpdateBehavior.md)
## Remarks

---
Before using the set accessor, validate that[CanSetUpdateBehavior(DataTableDataSourceUpdateBehavior)](M_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_CanSetUpdateBehavior.md)returnstrue.
If the behavior is changed to Automatic, the data operation will be refreshed synchronously.

Note that if DataLoadingBehavior is StoredData, then Automatic update behavior won't have any affect and thus cannot be set.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTableDataSourceOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)