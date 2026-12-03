# DataColumnProperties Class

| DataColumnProperties Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a collection of the properties in a column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataColumnPropertiesNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DataColumnProperties
```

The DataColumnProperties type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataColumnProperties](M_Spotfire_Dxp_Data_DataColumnProperties__ctor.md) | Initializes a new instance of the DataColumnProperties class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculatedExpression](P_Spotfire_Dxp_Data_DataColumnProperties_CalculatedExpression.md) | Gets the derived expression of the column. The calculated expression is the expression text after preprocessing the original expression (Expression). |
|   | [ColumnType](P_Spotfire_Dxp_Data_DataColumnProperties_ColumnType.md) | Gets or sets the column type of the column. |
|   | [Comparer](P_Spotfire_Dxp_Data_DataColumnProperties_Comparer.md) | Gets or sets the value comparer of the column. |
|   | [ContentType](P_Spotfire_Dxp_Data_DataColumnProperties_ContentType.md) | Gets or sets a more specific type of the data contained in a column of a certain DataType. |
|   | [DataType](P_Spotfire_Dxp_Data_DataColumnProperties_DataType.md) | Gets or sets the data type of the column. |
|   | [Description](P_Spotfire_Dxp_Data_DataColumnProperties_Description.md) | Gets or sets a textual description of the column. |
|   | [Expression](P_Spotfire_Dxp_Data_DataColumnProperties_Expression.md) | Gets the defining expression of the column. |
|   | [ExternalId](P_Spotfire_Dxp_Data_DataColumnProperties_ExternalId.md) | Gets or sets the external identifier of the column. |
|   | [ExternalName](P_Spotfire_Dxp_Data_DataColumnProperties_ExternalName.md) | Gets or sets the external name of the column. |
|   | [Formatter](P_Spotfire_Dxp_Data_DataColumnProperties_Formatter.md) | Gets or sets the value formatter of the column. |
|   | [IsValid](P_Spotfire_Dxp_Data_DataColumnProperties_IsValid.md) | Gets a value indicating whether the column has valid values: true if the column has valid values; otherwise, false. |
|   | [Item](P_Spotfire_Dxp_Data_DataColumnProperties_Item.md) | Gets or sets the value of a named property. |
|   | [Name](P_Spotfire_Dxp_Data_DataColumnProperties_Name.md) | Gets or sets the name of the column. |
|   | [PreferredAggregationMethod](P_Spotfire_Dxp_Data_DataColumnProperties_PreferredAggregationMethod.md) | Gets or sets the preferred aggregation method. If set to the name of an aggregation method, for instance "sum" or "avg", this method is used by plot heuristics when creating aggregated expressions from this column. |
|   | [PropertyNames](P_Spotfire_Dxp_Data_DataColumnProperties_PropertyNames.md) | Gets an enumeration of the names of all the properties in the column. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetProperty](M_Spotfire_Dxp_Data_DataColumnProperties_GetProperty.md) | Gets the value of a named property. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasPropertyValue](M_Spotfire_Dxp_Data_DataColumnProperties_HasPropertyValue.md) | Checks if the column has a value for a named property. |
|   | [Propagate(ImportContext)](M_Spotfire_Dxp_Data_DataColumnProperties_Propagate.md) | Create a new collection of column properties where all the properties that are defined in the DataPropertyRegistry with the DataPropertyAttributesIsPropagated are forwarded. |
|   | [Propagate(ImportContext, Boolean, IDataFormatter, DataType)](M_Spotfire_Dxp_Data_DataColumnProperties_Propagate_1.md) | Create a new collection of column properties where all the properties that are defined in the DataPropertyRegistry with the DataPropertyAttributesIsPropagated are forwarded. |
|   | [PropertyExists](M_Spotfire_Dxp_Data_DataColumnProperties_PropertyExists.md) | Checks if a property with a given name exists. |
|   | [SetCustomSortOrder](M_Spotfire_Dxp_Data_DataColumnProperties_SetCustomSortOrder.md) | Sets a custom sort order. The values in values must be of the same type as the values in the column. Column values not present in values will be sorted last. |
|   | [SetProperty](M_Spotfire_Dxp_Data_DataColumnProperties_SetProperty.md) | Sets the value of a named property. The property has to be defined in the DataPropertyRegistry and the value has to be of the same type as defined in the registry. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetCustomSortOrder](M_Spotfire_Dxp_Data_DataColumnProperties_TryGetCustomSortOrder.md) | Tries to get the custom sort order of the column, if any. |
Top
## Remarks

---
This collection can be
            retrieved from a[IDataColumn](T_Spotfire_Dxp_Data_IDataColumn.md),[DataColumn](T_Spotfire_Dxp_Data_DataColumn.md)or[DataRowReaderColumn](T_Spotfire_Dxp_Data_DataRowReaderColumn.md).
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)