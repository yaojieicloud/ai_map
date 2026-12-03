# ReplaceSpecificValueTransformation Constructor

| ReplaceSpecificValueTransformation Constructor | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Initializes a new instance of the[ReplaceSpecificValueTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public ReplaceSpecificValueTransformation( DataColumnSignature column, Object originalValue, Object newValue, IEnumerable<DataColumnSignature> rowIdentifyingColumns, IEnumerable<Object> rowIdentifyingColumnValues, bool warnWhenReplacingMultipleValues )
```

##### Parameters
columnType:[Spotfire.Dxp.DataDataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)The[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)for the column to be changed.originalValueType:SystemObjectThe value to be replaced in the column.newValueType:SystemObjectThe new value.rowIdentifyingColumnsType:System.Collections.GenericIEnumerable[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)A list of[DataColumnSignature](T_Spotfire_Dxp_Data_DataColumnSignature.md)for columns used to define the rows which contain the values to be replaced.rowIdentifyingColumnValuesType:System.Collections.GenericIEnumerableObjectThe values identifying the rows for the row identifying columns.warnWhenReplacingMultipleValuesType:SystemBooleanA value indicating whether a warning should be shown when the transformation replaces more than one value.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ReplaceSpecificValueTransformation Class](T_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)