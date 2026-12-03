# DataTransformationsOperationCanReplaceTransformations Method

| DataTransformationsOperationCanReplaceTransformations Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Checks whether it is possible to replace transformations.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataTransformationsOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataTransformationsOperationReplaceTransformations(IEnumerableDataTransformation)](M_Spotfire_Dxp_Data_DataOperations_DataTransformationsOperation_ReplaceTransformations.md)