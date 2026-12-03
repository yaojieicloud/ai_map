# WorkItemSetImmutableResult Method

| WorkItemSetImmutableResult Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Sets the immutable result.Namespace:[Spotfire.Dxp.Framework.Threading](N_Spotfire_Dxp_Framework_Threading.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[WorkItem Class](T_Spotfire_Dxp_Framework_Threading_WorkItem.md)[Spotfire.Dxp.Framework.Threading Namespace](N_Spotfire_Dxp_Framework_Threading.md)