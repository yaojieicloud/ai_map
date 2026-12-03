# SbdfTableMetadataBuilder Class

| SbdfTableMetadataBuilder Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents table and column metadata in SBDF.
## Inheritance Hierarchy

---
SystemObject[Spotfire.Dxp.Data.Formats.SbdfSbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md)Spotfire.Dxp.Data.Formats.SbdfSbdfTableMetadataBuilderNamespace:[Spotfire.Dxp.Data.Formats.Sbdf](N_Spotfire_Dxp_Data_Formats_Sbdf.md)Assembly:Spotfire.Dxp.Data.Formats.Sbdf (in Spotfire.Dxp.Data.Formats.Sbdf.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class SbdfTableMetadataBuilder : SbdfMetadataCollection
```

The SbdfTableMetadataBuilder type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [SbdfTableMetadataBuilder](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadataBuilder__ctor.md) | Initializes a new instance of the SbdfTableMetadataBuilder class. |
|   | [SbdfTableMetadataBuilder(SbdfTableMetadata)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadataBuilder__ctor_1.md) | Initializes a new instance of the SbdfTableMetadataBuilder class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Columns](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadataBuilder_Columns.md) | Gets the metadata for the columns of this table. |
|   | [Count](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_Count.md) | Gets the number of properties in the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [IsImmutable](P_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_IsImmutable.md) | Gets a value indicating whether this instance is immutable or not.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddColumn](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadataBuilder_AddColumn.md) | Adds metadata for the next column in the table. |
|   | [AddMetadataCollection](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddMetadataCollection.md) | Adds the contents of source to this instance.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [AddProperty(SbdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty.md) | Adds a new metadata property to the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [AddProperty(String, Int32)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty_1.md) | Adds a new metadata property to the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [AddProperty(String, String)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_AddProperty_2.md) | Adds a new metadata property to the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [Build](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfTableMetadataBuilder_Build.md) | Builds a new instance of the SbdfTableMetadata class, filled with the contents of this instance. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | [GetEnumerator](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetPropertyT](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_GetProperty__1.md) | Gets the value of a metadata property.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [RemoveProperty](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_RemoveProperty.md) | Removes the property with the specified name from the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetProperty(String, SbdfMetadataProperty)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_TryGetProperty.md) | Looks up a metadata property by name.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
|   | [TryGetPropertyT(String, T)](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_TryGetProperty__1.md) | Gets the value of a metadata property.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IEnumerableGetEnumerator](M_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection_System_Collections_IEnumerable_GetEnumerator.md) | Gets an enumerator with all metadata properties in the collection.(Inherited from[SbdfMetadataCollection](T_Spotfire_Dxp_Data_Formats_Sbdf_SbdfMetadataCollection.md).) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Formats.Sbdf Namespace](N_Spotfire_Dxp_Data_Formats_Sbdf.md)