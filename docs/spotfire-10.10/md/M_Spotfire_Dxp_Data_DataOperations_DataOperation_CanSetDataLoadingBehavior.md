# DataOperationCanSetDataLoadingBehavior Method

| DataOperationCanSetDataLoadingBehavior Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Checks whether the specified[DataLoadingBehavior](T_Spotfire_Dxp_Data_DataOperations_DataLoadingBehavior.md)can be set on this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataOperationDataLoadingBehavior](P_Spotfire_Dxp_Data_DataOperations_DataOperation_DataLoadingBehavior.md)