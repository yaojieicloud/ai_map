# StdfTableMetadataBuilder Class

| StdfTableMetadataBuilder Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents table and column metadata in STDF.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.Formats.StdfStdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md)Spotfire.Dxp.Data.Formats.StdfStdfTableMetadataBuilderNamespace:[Spotfire.Dxp.Data.Formats.Stdf](N_Spotfire_Dxp_Data_Formats_Stdf.md)Assembly:Spotfire.Dxp.Data.Formats.Stdf (in Spotfire.Dxp.Data.Formats.Stdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class StdfTableMetadataBuilder : StdfMetadataCollection
```

The StdfTableMetadataBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [StdfTableMetadataBuilder](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadataBuilder__ctor.md) | Initializes a new instance of the StdfTableMetadataBuilder class. |
|   | [StdfTableMetadataBuilder(StdfTableMetadata)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadataBuilder__ctor_1.md) | Initializes a new instance of the StdfTableMetadataBuilder class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Columns](P_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadataBuilder_Columns.md) | Gets the metadata for the columns of this table. |
|   | [Count](P_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_Count.md) | Gets the number of properties in the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | [IsImmutable](P_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_IsImmutable.md) | Gets a value indicating whether this instance is immutable or not.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumn](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadataBuilder_AddColumn.md) | Adds metadata for the next column in the table. |
|   | [AddOrReplaceProperty](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddOrReplaceProperty.md) | Adds or replaces a metadata property to the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | [AddProperty(StdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddProperty.md) | Adds a new metadata property to the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | [AddProperty(String, Int32)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddProperty_1.md) | Adds a new metadata property to the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | [AddProperty(String, String)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_AddProperty_2.md) | Adds a new metadata property to the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | [Build](M_Spotfire_Dxp_Data_Formats_Stdf_StdfTableMetadataBuilder_Build.md) | Builds a new instance of the StdfTableMetadata class, filled with the contents of this instance. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPropertyT](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_GetProperty__1.md) | Gets the value of a metadata property.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [RemoveProperty](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_RemoveProperty.md) | Removes the property with the specified name from the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetProperty(String, StdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_TryGetProperty.md) | Looks up a metadata property by name.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
|   | [TryGetPropertyT(String, T)](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_TryGetProperty__1.md) | Gets the value of a metadata property.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection_System_Collections_IEnumerable_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection.(Inherited from[StdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Stdf_StdfMetadataCollection.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Stdf Namespace](N_Spotfire_Dxp_Data_Formats_Stdf.md)