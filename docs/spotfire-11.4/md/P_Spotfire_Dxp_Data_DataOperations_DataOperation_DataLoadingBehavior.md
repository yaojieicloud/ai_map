# DataOperationDataLoadingBehavior Property

| DataOperationDataLoadingBehavior Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the[DataLoadingBehavior](T_Spotfire_Dxp_Data_DataOperations_DataLoadingBehavior.md)for this operation.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public virtual DataLoadingBehavior DataLoadingBehavior { get; set; }
```

##### Property Value
Type:[DataLoadingBehavior](T_Spotfire_Dxp_Data_DataOperations_DataLoadingBehavior.md)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if changing to the specified data loading behavior is not possible. |

## Remarks

---
Before using the set accessor, validate that[CanSetDataLoadingBehavior(DataLoadingBehavior)](M_Spotfire_Dxp_Data_DataOperations_DataOperation_CanSetDataLoadingBehavior.md)istrue.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)