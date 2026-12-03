# ReplaceSpecificValueTransformation Constructor

| ReplaceSpecificValueTransformation Constructor | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Initializes a new instance of the[ReplaceSpecificValueTransformation](T_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation.md)class.Namespace:[Spotfire.Dxp.Data.Transformations](N_Spotfire_Dxp_Data_Transformations.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ReplaceSpecificValueTransformation Class](T_Spotfire_Dxp_Data_Transformations_ReplaceSpecificValueTransformation.md)[Spotfire.Dxp.Data.Transformations Namespace](N_Spotfire_Dxp_Data_Transformations.md)