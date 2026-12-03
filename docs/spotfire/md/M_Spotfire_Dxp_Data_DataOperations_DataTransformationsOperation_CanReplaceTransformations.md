# DataTransformationsOperationCanReplaceTransformations Method

| DataTransformationsOperationCanReplaceTransformations Method | Spotfire 15.1 API Reference |
| --- | --- |
Checks whether it is possible to replace transformations.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataTransformationsOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataTransformationsOperationReplaceTransformations(IEnumerableDataTransformation)](M_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation_ReplaceTransformations.md)