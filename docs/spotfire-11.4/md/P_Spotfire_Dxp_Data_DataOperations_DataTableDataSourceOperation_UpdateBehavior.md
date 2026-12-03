# DataTableDataSourceOperationUpdateBehavior Property

| DataTableDataSourceOperationUpdateBehavior Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the[DataTableDataSourceUpdateBehavior](T_Spotfire_Dxp_Data_Import_DataTableDataSourceUpdateBehavior.md).Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableDataSourceOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)