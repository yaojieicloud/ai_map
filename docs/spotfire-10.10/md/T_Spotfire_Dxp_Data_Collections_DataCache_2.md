# DataCacheTKey, TValue Class

| DataCacheTKey, TValue Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
DataCacheTKey, TValueprovides caching functionality for objects of different types, see list below. 

            Since the size of the stored objects need to be known to be able to trim the cache size, only a selected subset of types are allowed to be stored.Objects can be removed from the cache in one of the following situations:- An object is explicitly removed through a call to[Remove(TKey)](M_Spotfire_Dxp_Data_Collections_DataCache_2_Remove.md).- An object has not been fetched within a certain time period. This time period is controlled through a setting.- The system is running low on memory and therefore the cache is reduced in size.The owner of the cache is responsible for providing unique keys for each object to store in the cache.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.CollectionsDataCacheTKey, TValueNamespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class DataCache<TKey, TValue> : IDisposable
```

##### Type Parameters
TKeyThe type of the key.TValueThe type of the data to store.The following types are allowed to use:PageableList<T>. Note that an object of type PageableList<T> must be in read-only state to be stored in the cache.intdecimaldoublestringDateTimeBinaryLargeObjectTimeSpan. This is new in 3.1.0.bool. This is new in 3.1.0.float. This is new in 3.1.0.long. This is new in 3.1.0.DataValue<int>DataValue<decimal>DataValue<double>DataValue<string>DataValue<DateTime>DataValue<BinaryLargeObject>DataValue<TimeSpan>. This is new in 3.1.0.DataValue<bool>. This is new in 3.1.0.DataValue<float>. This is new in 3.1.0.DataValue<long>. This is new in 3.1.0.
The DataCacheTKey, TValue type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [DataCacheTKey, TValue](M_Spotfire_Dxp_Data_Collections_DataCache_2__ctor.md) | Initializes a new instance of the DataCacheTKey, TValue class that is empty. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Count](P_Spotfire_Dxp_Data_Collections_DataCache_2_Count.md) | Gets the count of objects currently in the cache. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clear](M_Spotfire_Dxp_Data_Collections_DataCache_2_Clear.md) | Removes all keys and values from the DataCacheTKey, TValue. |
|   | [Dispose](M_Spotfire_Dxp_Data_Collections_DataCache_2_Dispose.md) | Clears all items from the cache. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [Remove](M_Spotfire_Dxp_Data_Collections_DataCache_2_Remove.md) | Removes the value with the specified key from the DataCacheTKey, TValue. |
|   | [Set](M_Spotfire_Dxp_Data_Collections_DataCache_2_Set.md) | Sets a value for a certain key. If the key already exists in this cache the corresponding value is replaced. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [TryGetValue](M_Spotfire_Dxp_Data_Collections_DataCache_2_TryGetValue.md) | Tries to get a value for a certain key. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)