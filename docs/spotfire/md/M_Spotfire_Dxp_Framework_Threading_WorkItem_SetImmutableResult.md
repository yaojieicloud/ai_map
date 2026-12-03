# WorkItemSetImmutableResult Method

| WorkItemSetImmutableResult Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets the immutable result.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void SetImmutableResult( Object result )
```

##### Parameters
resultType:SystemObjectThe result.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if called twice. |
| ArgumentException | Thrown if the result cannot get cached. |

## Remarks

---
If the result is a cacheable object, the immutable result property

            will return the wrapped object.

            Allowed result values are:
- null
- string
- int
- uint
- short
- ushort
- byte
- DateTime
- TimeSpan
- double
- float
- decimal
- long
- bool
- CacheableObject

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)