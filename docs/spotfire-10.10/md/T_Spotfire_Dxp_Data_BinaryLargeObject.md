# BinaryLargeObject Class

| BinaryLargeObject Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a value of datatype[Binary](F_Spotfire_Dxp_Data_DataType_Binary.md). 

            The inner representation of the data is not accessible directly, instead aBinaryLargeObjectis created from a byte stream and the data is retrieved through a byte stream.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataBinaryLargeObjectNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(6, 0)] public sealed class BinaryLargeObject : ISerializable, IComparable, IComparable<BinaryLargeObject>, IEquatable<BinaryLargeObject>, IDisposable
```

The BinaryLargeObject type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CompareTo](M_Spotfire_Dxp_Data_BinaryLargeObject_CompareTo.md) | Compares the bytes in this binary object with the other binary object. |
|   | [Create](M_Spotfire_Dxp_Data_BinaryLargeObject_Create.md) | Creates a BinaryLargeObject by reading data from a stream. Starts reading binary data from the current position of the stream and stops at the end of the stream. When done, the position in the stream is at the end of the stream. |
|   | [Dispose](M_Spotfire_Dxp_Data_BinaryLargeObject_Dispose.md) | Disposes this object and frees any resources held by it. |
|   | [Equals(Object)](M_Spotfire_Dxp_Data_BinaryLargeObject_Equals_1.md) | Compares the bytes in this binary large object with the other binary large object. If the other object is not a BinaryLargeObject then this method returns false.(OverridesObjectEquals(Object).) |
|   | [Equals(BinaryLargeObject)](M_Spotfire_Dxp_Data_BinaryLargeObject_Equals.md) | Compares the bytes in this binary large object with the other binary large object. |
|   | [GetByteStream](M_Spotfire_Dxp_Data_BinaryLargeObject_GetByteStream.md) | Returns a stream from where the byte representation of the object can be retrieved. |
|   | [GetHashCode](M_Spotfire_Dxp_Data_BinaryLargeObject_GetHashCode.md) | Gets the hash code for the binary object.(OverridesObjectGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
Top
## Explicit Interface Implementations

---

|   | Name | Description |
| --- | --- | --- |
|   | [IComparableCompareTo](M_Spotfire_Dxp_Data_BinaryLargeObject_System_IComparable_CompareTo.md) | Compares the current instance with another object of the same type and returns an integer that indicates whether the current instance precedes, follows, or occurs in the same position in the sort order as the other object. |
|   | [ISerializableGetObjectData](M_Spotfire_Dxp_Data_BinaryLargeObject_System_Runtime_Serialization_ISerializable_GetObjectData.md) | Get Object Data. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)