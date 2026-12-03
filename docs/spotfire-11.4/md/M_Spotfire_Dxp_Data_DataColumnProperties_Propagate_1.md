# DataColumnPropertiesPropagate Method (ImportContext, Boolean, IDataFormatter, DataType)

| DataColumnPropertiesPropagate Method (ImportContext, Boolean, IDataFormatter, DataType) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Create a new collection of column properties where all the

            properties that are defined in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)with the[DataPropertyAttributes](T_Spotfire_Dxp_Data_DataPropertyAttributes.md)IsPropagatedare forwarded.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public DataColumnProperties Propagate( ImportContext importContext, bool propagateUnknownProperties, IDataFormatter suggestedFormatter, DataType resultType )
```

##### Parameters
importContextType:[Spotfire.Dxp.Data.ImportImportContext](T_Spotfire_Dxp_Data_Import_ImportContext.md)The import context.propagateUnknownPropertiesType:SystemBooleanA setting which defined if properties that

            are not defined in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)should be propagated.suggestedFormatterType:[Spotfire.Dxp.Data.FormattersIDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)The suggested[IDataFormatter](T_Spotfire_Dxp_Data_Formatters_IDataFormatter.md)for

            the resulting property collection.resultTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The[DataType](P_Spotfire_Dxp_Data_DataColumnProperties_DataType.md)that should be used for the

            resulting property collection.
##### Return Value
Type:[DataColumnProperties](T_Spotfire_Dxp_Data_DataColumnProperties.md)A new collection of properties where the propagatable properties are

            propagated.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | importContextisnull.<br>-or-<br>suggestedFormatterisnull.<br>-or-<br>resultTypeisnull. |

## Remarks

---
ThesuggestedFormatteris just a suggestion and heuristics

            are applied to determine if thesuggestedFormatteror the original

            formatter should be used. If a specific formatter should be set then set this formatter

            after the propagation has been done.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)Propagate Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)