# DataTransformationsOperationCanReplaceTransformations Method

| DataTransformationsOperationCanReplaceTransformations Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Checks whether it is possible to replace transformations.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public bool CanReplaceTransformations()
```

##### Return Value
Type:Booleantrueif replacing transformations is possible; otherwisefalse
## Remarks

---
Note that regardless of whether this method returnstrue, it is never possible to replace the

            current transformations with an empty list.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataTransformationsOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataTransformationsOperationReplaceTransformations(IEnumerableDataTransformation)](M_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation_ReplaceTransformations.md)