# DataFunctionOutputCollectionSetDataColumnPropertyOutput Method

| DataFunctionOutputCollectionSetDataColumnPropertyOutput Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the output to a update a[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)for theoutputParameter.

            If the property is not present it will be created.Namespace:[Spotfire.Dxp.Data.DataFunctions](N_Spotfire_Dxp_Data_DataFunctions.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public PropertyOutput SetDataColumnPropertyOutput( OutputParameter outputParameter, string propertyName, DataColumn dataColumn )
```

##### Parameters
outputParameterType:[Spotfire.Dxp.Data.DataFunctionsOutputParameter](T_Spotfire_Dxp_Data_DataFunctions_OutputParameter.md)The output parameter.propertyNameType:SystemStringThe property name.dataColumnType:[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)The data column.
##### Return Value
Type:[PropertyOutput](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutput.md)The newly created[PropertyOutput](T_Spotfire_Dxp_Data_DataFunctions_PropertyOutput.md).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Thrown if any of the inputs are null. |
| ArgumentException | Thrown ifpropertyNameis the empty string. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataFunctionOutputCollection Class](T_Spotfire_Dxp_Data_DataFunctions_DataFunctionOutputCollection.md)[Spotfire.Dxp.Data.DataFunctions Namespace](N_Spotfire_Dxp_Data_DataFunctions.md)