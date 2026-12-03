# DataFunctionInputCollectionSetInput Method (InputParameter, String, Boolean, DataSelection)

| DataFunctionInputCollectionSetInput Method (InputParameter, String, Boolean, DataSelection) | Spotfire 15.1 API Reference |
| --- | --- |
Sets the[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)for an[InputParameter](T_Spotfire_Dxp_Data_DataFunctions_InputParameter.md)using an expression

            representing a list of column expressions. The value is calculated on the intersection of all the input selections.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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

            If multiple selections are sent as input then the resulting rows will be the rows that are included in all the

            selections.
##### Return Value
Type:[DataFunctionInput](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInput.md)The newly created input.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataFunctionInputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionInputCollection.md)SetInput Overload[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)