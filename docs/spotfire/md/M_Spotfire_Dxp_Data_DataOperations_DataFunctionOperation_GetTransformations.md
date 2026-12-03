# DataFunctionOperationGetTransformations Method

| DataFunctionOperationGetTransformations Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets a copy of the[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)s performed on the result of the[DataFunction](P_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_DataFunction.md)output.Namespace:[Spotfire.Dxp.Data.DataOperations](N_Spotfire_Dxp_Data_DataOperations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<DataTransformation> GetTransformations()
```

##### Return Value
Type:IList[DataTransformation](T_Spotfire_Dxp_Data_DataTransformation.md)A list of data transformations.
## Remarks

---
The list may be empty if no transformations exist, or if[DataFunction](P_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation_DataFunction.md)isnull.
After modifying the list, use ReplaceTransformations(IEnumerableDataTransformation) to apply changes.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionOperation Class](T_Spotfire_Dxp_Data_DataOperations_DataFunctionOperation.md)[Spotfire.Dxp.Data.DataOperations Namespace](N_Spotfire_Dxp_Data_DataOperations.md)