# DataFunctionInputCollectionTryGetValue Method

| DataFunctionInputCollectionTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)for the given[InputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md).Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionInputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)