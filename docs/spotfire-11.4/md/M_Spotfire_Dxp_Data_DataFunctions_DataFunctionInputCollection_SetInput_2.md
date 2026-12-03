# DataFunctionInputCollectionSetInput Method (InputParameter, String, Boolean, DataSelection)

| DataFunctionInputCollectionSetInput Method (InputParameter, String, Boolean, DataSelection) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets the[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)for an[InputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md)using an expression

            representing a list of column expressions. The value is calculate on the intersection of all the input selections.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataFunctionInput SetInput( InputParameter inputParameter, string expression, bool includeActiveFiltering, params DataSelection[] selections )
```

##### Parameters
inputParameterType:[Spotfire.Dxp.Data.DataFunctionsInputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md)The input parameter.expressionType:SystemStringThe expression that defines the input. This is comma separated list of column expressions with qualified table names that

            may only refer to one single table.includeActiveFilteringType:SystemBooleanA value indicating whether the active filtering be included in the 

            selections or not.selectionsType:[Spotfire.Dxp.DataDataSelection](T_Spotfire_Dxp_Data_DataSelection.md)The selections that define which rows to use to calculate the expression result.

            If multiple selections are sent as input then they will resulting rows will be the rows that are included in all the

            selections.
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