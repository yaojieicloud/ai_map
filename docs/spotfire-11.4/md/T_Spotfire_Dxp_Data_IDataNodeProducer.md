# IDataNodeProducer Interface

| IDataNodeProducer Interface | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
This is the interface for creating data nodes.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public interface IDataNodeProducer
```

The IDataNodeProducer type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Next](M_Spotfire_Dxp_Data_IDataNodeProducer_Next.md) | Retrieve the next data node which may or may not be the same as the previous data node. |
Top
## Remarks

---
This interface is used when iterating over a collection but one wants
            to reuse the same DataNode for each iteration.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)