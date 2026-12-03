# SourceViewCanAddTransformationsAfter Method

| SourceViewCanAddTransformationsAfter Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Checks whether it is possible to add transformations after the specifiedoperation.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10
## See Also

---

##### Reference
[SourceView Class](T_Spotfire_Dxp_Data_SourceView.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[SourceViewAddTransformationsAfter(DataOperation, IEnumerableDataTransformation)](M_Spotfire_Dxp_Data_SourceView_AddTransformationsAfter.md)