# DataTableDataSourceOperationCanSetUpdateBehavior Method

| DataTableDataSourceOperationCanSetUpdateBehavior Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Checks whether the specified[DataTableDataSourceUpdateBehavior](T_Spotfire_Dxp_Data_Import_DataTableDataSourceUpdateBehavior.md)can be set as[UpdateBehavior](P_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation_UpdateBehavior.md)for this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool CanSetUpdateBehavior( DataTableDataSourceUpdateBehavior behavior )
```

##### Parameters
behaviorType:[Spotfire.Dxp.Data.ImportDataTableDataSourceUpdateBehavior](T_Spotfire_Dxp_Data_Import_DataTableDataSourceUpdateBehavior.md)The behavior to check.
##### Return Value
Type:Booleantrueif the specified update behavior can be set; otherwisefalse.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTableDataSourceOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataTableDataSourceOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)