# DataOperationCanSetDataLoadingBehavior Method

| DataOperationCanSetDataLoadingBehavior Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Checks whether the specified[DataLoadingBehavior](T_Spotfire_Dxp_Data_DataOperations_DataLoadingBehavior.md)can be set on this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataOperationDataLoadingBehavior](P_Spotfire_Dxp_Data_DataOperations_DataOperation_DataLoadingBehavior.md)