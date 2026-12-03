# DataColumnSignature Class

| DataColumnSignature Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A data column signature is used to identify matching columns in

            the context of linked data. It contains certain key properties,

            such as the name, data type, and external id of a previously known column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataDataColumnSignatureNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] [ImmutableAttribute] public sealed class DataColumnSignature : IEquatable<DataColumnSignature>, ISerializable
```

The DataColumnSignature type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataColumnSignature(DataColumnProperties)](M_Spotfire_Dxp_Data_DataColumnSignature__ctor.md) | Creates a column signature from a properties collection for a column. |
|   | [DataColumnSignature(DataRowReaderColumn)](M_Spotfire_Dxp_Data_DataColumnSignature__ctor_1.md) | Creates a column signature for a column retrieved from a DataRowReader. |
|   | [DataColumnSignature(IDataColumn)](M_Spotfire_Dxp_Data_DataColumnSignature__ctor_2.md) | Creates a column signature for a given column. |
|   | [DataColumnSignature(String, DataType)](M_Spotfire_Dxp_Data_DataColumnSignature__ctor_3.md) | Creates a column signature from the name and data type of column. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ContentType](P_Spotfire_Dxp_Data_DataColumnSignature_ContentType.md) | The content type of the column. |
|   | [DataType](P_Spotfire_Dxp_Data_DataColumnSignature_DataType.md) | The data type of the column. |
|   | [ExternalIdentifier](P_Spotfire_Dxp_Data_DataColumnSignature_ExternalIdentifier.md) | The external identifier of the column, may be null. The external ID is typically a GUID that comes from IS. |
|   | [ExternalName](P_Spotfire_Dxp_Data_DataColumnSignature_ExternalName.md) | The external name of the column, may be null. The external name is the name as it was originally named in the data source. |
|   | [Name](P_Spotfire_Dxp_Data_DataColumnSignature_Name.md) | The name of the column, may not be null. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equals(Object)](M_Spotfire_Dxp_Data_DataColumnSignature_Equals_1.md) | Determines whether the specified Object is equal to the current Object.(OverridesObjectEquals(Object).) |
|   | [Equals(DataColumnSignature)](M_Spotfire_Dxp_Data_DataColumnSignature_Equals.md) | Compares a signature instance to another for equality. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_DataColumnSignature_GetHashCode.md) | Serves as a hash function for a particular type. GetHashCode is suitable for use in hashing algorithms and data structures like a hash table.(OverridesObjectGetHashCode.) |
|   | [GetObjectData](M_Spotfire_Dxp_Data_DataColumnSignature_GetObjectData.md) | Implements ISerializable. |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Data_DataColumnSignature_ToString.md) | Returns a String that represents the current Object.(OverridesObjectToString.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)