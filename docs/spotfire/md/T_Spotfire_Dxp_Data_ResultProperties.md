# ResultProperties Class

| ResultProperties Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents the metadata about the result 
            from a data source, transformation or calculation.
            These properties are used to set properties on
            the resulting data table.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataResultPropertiesNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] public sealed class ResultProperties
```

The ResultProperties type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ResultProperties](M_Spotfire_Dxp_Data_ResultProperties__ctor.md) | Initializes a new instance of the ResultProperties class. Creates an empty result properties collection. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [PropertyNames](P_Spotfire_Dxp_Data_ResultProperties_PropertyNames.md) | Gets a list of the names of all properties for this instance. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | [GetProperty](M_Spotfire_Dxp_Data_ResultProperties_GetProperty.md) | Gets the value of a named property. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [HasPropertyValue](M_Spotfire_Dxp_Data_ResultProperties_HasPropertyValue.md) | Checks a value exists for a named property. |
|   | [Propagate](M_Spotfire_Dxp_Data_ResultProperties_Propagate.md) | Create a new collection of result properties where all the correct properties are forwarded. |
|   | [PropertyExists](M_Spotfire_Dxp_Data_ResultProperties_PropertyExists.md) | Checks if a property with a given name exists. |
|   | [SetProperty](M_Spotfire_Dxp_Data_ResultProperties_SetProperty.md) | Sets the value of a named property. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Also used to propagate metadata within a[DataFlow](T_Spotfire_Dxp_Data_DataFlow.md)or between table operations, like[AddColumns(DataSource, AddColumnsSettings)](M_Spotfire_Dxp_Data_DataTable_AddColumns.md)or[AddRows(DataSource, AddRowsSettings)](M_Spotfire_Dxp_Data_DataTable_AddRows.md)
This collection is almost always read-only except in custom implementations (like in a DataRowReader) where the implementor is creating the result properties.

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)