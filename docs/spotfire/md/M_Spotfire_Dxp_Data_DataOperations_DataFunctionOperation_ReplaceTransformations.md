# DataFunctionOperationReplaceTransformations Method

| DataFunctionOperationReplaceTransformations Method | Spotfire 15.1 API Reference |
| --- | --- |
Replaces the current (if any)[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s performed on the result of the[DataFunction](P_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_DataFunction.md)output, 

            with the supplied transformations.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void ReplaceTransformations( IEnumerable<DataTransformation> transformations )
```

##### Parameters
transformationsType:System.Collections.GenericIEnumerable[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)The new transformations.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if replacing the transformations is not possible. |

## Remarks

---
Before calling this method, validate that[CanReplaceTransformations](M_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_CanReplaceTransformations.md)istrue.
To remove all transformations, supply an empty transformations parameter.

The data function will be re-executed synchronously, and all its outputs will be updated.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataFunctionOperationGetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_GetTransformations.md)