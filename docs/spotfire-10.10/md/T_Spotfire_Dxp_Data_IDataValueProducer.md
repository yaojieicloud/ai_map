# IDataValueProducer Interface

| IDataValueProducer Interface | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Producer interface for data values, used with enumerators.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)