# DataFunctionOperationReplaceTransformations Method

| DataFunctionOperationReplaceTransformations Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Replaces the current (if any)[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s performed on the result of the[DataFunction](P_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_DataFunction.md)output, 

            with the supplied transformations.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)[DataFunctionOperationGetTransformations](M_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_GetTransformations.md)