# IDataValueProducer Interface

| IDataValueProducer Interface | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Producer interface for data values, used with enumerators.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("The IDataValueProducer interface is an obsolete precursor to the Cursor framework.")] public interface IDataValueProducer
```

The IDataValueProducer type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Next](M_Spotfire_Dxp_Data_IDataValueProducer_Next.md) | Obsolete.Produces the next instance. This may or may not be different from the previous instance, depending on the implementation. |
Top
## Remarks

---
This interface is used when iterating over a collection but one wants
            to reuse the same DataValue for each iteration.
## Version Information

---

##### 
Supported in: 14.0, 12.5, 12.4, 12.3, 12.2, 12.1Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)