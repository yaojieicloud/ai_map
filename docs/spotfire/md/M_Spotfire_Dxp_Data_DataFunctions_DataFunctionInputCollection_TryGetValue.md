# DataFunctionInputCollectionTryGetValue Method

| DataFunctionInputCollectionTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)for the given[InputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( InputParameter inputParameter, out DataFunctionInput dataFunctionInput )
```

##### Parameters
inputParameterType:[Spotfire.Dxp.Data.DataFunctionsInputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md)The input parameter.dataFunctionInputType:[Spotfire.Dxp.Data.DataFunctionsDataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)The input definition.
##### Return Value
Type:BooleanTrue if it was possible to get the input; false otherwise.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionInputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)