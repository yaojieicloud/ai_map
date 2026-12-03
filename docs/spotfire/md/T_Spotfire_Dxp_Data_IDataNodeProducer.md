# IDataNodeProducer Interface

| IDataNodeProducer Interface | Spotfire 15.1 API Reference |
| --- | --- |
This is the interface for creating data nodes.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)