# SourceViewCanAddTransformationsAfter Method

| SourceViewCanAddTransformationsAfter Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Checks whether it is possible to add transformations after the specifiedoperation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool CanAddTransformationsAfter( DataOperation operation )
```

##### Parameters
operationType:[Spotfire.Dxp.Data.DataOperationsDataOperation](T_Spotfire_Dxp_Data_DataOperations_DataOperation.md)The operation to add transformations after.
##### Return Value
Type:Booleantrueif transformations can be added after the operation; otherwisefalse.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[SourceViewAddTransformationsAfter(DataOperation, IEnumerableDataTransformation)](M_Spotfire_Dxp_Data_SourceView_AddTransformationsAfter.md)