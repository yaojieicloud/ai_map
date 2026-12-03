# DataFunctionInputCollectionSetInput Method (InputParameter, String)

| DataFunctionInputCollectionSetInput Method (InputParameter, String) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)for an[InputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md)using an expression

            representing a list of column expressions. The value is calculate on all rows in the input.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataFunctionInput SetInput( InputParameter inputParameter, string expression )
```

##### Parameters
inputParameterType:[Spotfire.Dxp.Data.DataFunctionsInputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md)The input parameter.expressionType:SystemStringThe expression that defines the input. This is comma separated list of column expressions with qualified table names that

            may only refer to one single table.
##### Return Value
Type:[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)The newly created input.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataFunctionInputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInputCollection.md)SetInput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)