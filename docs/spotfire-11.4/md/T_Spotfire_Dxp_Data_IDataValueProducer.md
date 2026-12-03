# IDataValueProducer Interface

| IDataValueProducer Interface | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Producer interface for data values, used with enumerators.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public interface IDataValueProducer
```

The IDataValueProducer type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Next](M_Spotfire_Dxp_Data_IDataValueProducer_Next.md) | Produces the next instance. This may or may not be different from the previous instance, depending on the implementation. |
Top
## Remarks

---
This interface is used when iterating over a collection but one wants
            to reuse the same DataValue for each iteration.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)