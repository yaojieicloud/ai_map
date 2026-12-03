# DataOperationCanSetDataLoadingBehavior Method

| DataOperationCanSetDataLoadingBehavior Method | Spotfire 15.1 API Reference |
| --- | --- |
Checks whether the specified[DataLoadingBehavior](T_Spotfire_Dxp_Data_DataOperations_DataLoadingBehavior.md)can be set on this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public virtual bool CanSetDataLoadingBehavior( DataLoadingBehavior behavior )
```

##### Parameters
behaviorType:[Spotfire.Dxp.Data.DataOperationsDataLoadingBehavior](T_Spotfire_Dxp_Data_DataOperations_DataLoadingBehavior.md)The behavior to check.
##### Return Value
Type:Booleantrueif the specified behavior can be set,falseotherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataOperationDataLoadingBehavior](P_Spotfire_Dxp_Data_DataOperations_DataOperation_DataLoadingBehavior.md)