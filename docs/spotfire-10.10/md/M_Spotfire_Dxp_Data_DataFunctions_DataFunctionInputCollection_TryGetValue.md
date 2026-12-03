# DataFunctionInputCollectionTryGetValue Method

| DataFunctionInputCollectionTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)for the given[InputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionInputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)