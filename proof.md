# Two kicks and the orientation ceiling

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. A quantum versus classical question with results for review.

## 1. How far can two impulses go?

A polar rotor starts in its isotropic ground state. Two instantaneous dipole kicks, both along a fixed axis but of arbitrary signed strengths, are separated and followed by free rotation. We ask whether quantum evolution can beat the **best classical two-kick orientation**. Orientation here is the absolute mean direction cosine at a chosen time, not overlap with a target vector or duration above a threshold.

Our results for review are:

- The classical supremum $C$ is attained, even with strictly positive delays, and
$$
 0.97266306581277167<C<0.97266306581277168 .
$$
This is a global computer-assisted enclosure over unbounded controls.
- Quantum evolution can approach $C$ by a short-time scaling. We give an operator proof with an $O(h^2)$ error at fixed scaled controls, where strengths grow as $1/h$.
- Explicit finite quantum kicks give orientation greater than $0.97036$, certified without a level truncation assumption.

The open issue is the opposite inequality. The short-time construction need not exhaust strategies using quantum revivals or very different scales for the two kicks.

The model is an ideal phase operation on a rigid rotor. It does not assume that an arbitrarily strong, instantaneous, uncompensated electric pulse can propagate in free space. This distinction is significant for the physical interpretation [2].

Sections 2–4 define the comparison, Sections 5–8 give the quantum lower bound and Sections 9–19 certify the classical optimum. The final sections describe quantum tests and context.

\newpage

## 2. Two precise objectives

On $L^2(S^2,d\sigma/4\pi)$ let $Z=n_z=\cos\theta$ act by multiplication, where $n$ is the unit direction of the rotor. The initial vector is the constant $1$. Use the nonpositive spherical Laplacian $\Delta$, and define
$$
 K_A=e^{iAZ},\qquad U_s=e^{is\Delta/2}.
$$
Thus degree $j$ evolves by $e^{-isj(j+1)/2}$. All free waits are periodic modulo $2\pi$. Put
$$
 \begin{aligned}
 \psi&=U_t K_B U_s K_A 1,\\
 Q&=\sup_{A,B\in\mathbb R,\ s,t\ge0}|\langle\psi,Z\psi\rangle|.
 \end{aligned}
$$
There is no angular momentum cutoff and no bound on either impulse.

For comparison define
$$
 \begin{aligned}
 F(a,b,c)&=\frac12\int_0^\pi \sin\theta\,
 \cos\big(\theta-b\sin\theta-c\sin(\theta-a\sin\theta)\big)\,d\theta,\\
 C&=\sup_{a,b,c\in\mathbb R}|F(a,b,c)|.
 \end{aligned}
$$

**Prove or disprove $Q=C$.** Equivalently, in view of the lower bound below, can a finite pair give strictly larger orientation than $C$? A certified output above the upper endpoint on page one would disprove equality. The exact integral supremum, not a rounded decimal, is the threshold.

The comparison uses a cold ensemble. Classically directions are initially uniform on the sphere and angular velocities vanish. The enlarged three-parameter classical formula allows signs of the two effective waits to be chosen freely. We show that the largest value is possible even when both are positive.

\newpage

## 3. The classical control map

Take moment of inertia one and use the continued polar angle on each meridian. An impulse of signed strength $A$ changes its velocity by $-A\sin\theta$ from the integrated potential $-A\cos\theta$. The continuation avoids any reflection rule at the poles and gives the correct direction cosine there as well.

After the first wait $s$ the angle is $\theta-A s\sin\theta$. The second kick adds $-B\sin(\theta-A s\sin\theta)$ to the existing velocity. The angle at the final observation is
$$
 \theta-A(s+t)\sin\theta-Bt\sin(\theta-As\sin\theta).
$$
Averaging over the initially isotropic directions yields $F$ with
$$
 a=As,\qquad b=A(s+t),\qquad c=Bt .
$$
Conversely, whenever $0<a<b$, take $A=1$, $s=a$, $t=b-a$ and $B=c/(b-a)$. Signed waits suffice for arbitrary $a,b,c$ with $a\ne b$ by the same formulas. Other triples follow by continuity for the purpose of taking a supremum.

We will certify that after using
$$
 F(-a,-b,-c)=-F(a,b,c)
$$
to restrict to $a\ge0$, every maximizer lies within coordinate distance $1/4096$ of
$$
 v_*=(2.80653525369248,\ 2.88624664382383,\ 1.39772668449221).
$$
The reflection identity follows by replacing $\theta$ by $\pi-\theta$ in the integral. In this neighborhood $0<a<b$ and $c>0$. In particular the sign relaxation on the classical side does not artificially inflate the benchmark.

\newpage

## 4. Two different obstacles to optimization

Classically the controls are unbounded. Fast oscillation of the integrand suggests cancellation, but large $b$ and $c$ can nearly cancel when $a$ is small. We first use paired directions to obtain necessary conditions depending on only two controls. The near-zero part uses $ac$ instead of $c$. We handle the remaining unbounded parts by integration by parts. This leaves a finite subdivision problem.

Quantum mechanically the wait parameters are compact but the kicks are not. Small free times do not imply a perturbative effect for large kicks. For example fix real $\alpha,\beta$ and $s,t$, let $h>0$ tend to zero and use
$$
 \psi_h=U_{ht}K_{\beta/h}U_{hs}K_{\alpha/h}1 .
$$
Negative free times can be implemented in this model by adding whole periods. We prove
$$
 \langle\psi_h,Z\psi_h\rangle
   =F(\alpha s,\alpha(s+t),\beta t)+O(h^2).
 \tag{1}
$$
This implies $Q\ge C$ by Section 3. For the actual maximizing classical triple the two waits can even be taken positive without using revivals.

Equation (1) imposes no sign on the first correction. Nor does it give a uniform bound when scaled controls escape a fixed compact set. In particular, using the certified bound on $F$ as though it applied directly to all quantum controls would assume what is at issue.

The proof below compares Heisenberg coordinates on smooth test functions. It does not propagate a single phase through a focusing point, so there is no restriction that the angular map remain one-to-one.

\newpage

## 5. Heisenberg equations on the sphere

Write $z$ for the vertical unit vector, $N$ for multiplication by the vector $n$ and
$$
 L=-ih\,n\times\nabla,\qquad H=L^2/2=-h^2\Delta/2.
$$
The gradient can be taken tangentially. All identities below first act on smooth functions; free propagation preserves smoothness by the spherical harmonic expansion and the kicks are smooth multipliers for each fixed nonzero $h$.

For scaled free time $v$, the unitary is $U_{hv}=\exp(-ivH/h)$. We have
$$
 \frac{i}{h}[H,N]=\tfrac12(L\times N-N\times L)
 =L\times N-ihN .
$$
Indeed $[L_j,N_k]=ih\sum_m\varepsilon_{jkm}N_m$, so $L\times N=-N\times L+2ihN$. Also $L$ is conserved by the free dynamics. A kick $K_{\gamma/h}$ leaves $N$ unchanged and
$$
 K_{\gamma/h}^*L K_{\gamma/h}=L+\gamma N\times z.
$$

Let $T$ be the total Schrödinger evolution up to the beginning of a free segment. Its Heisenberg angular momentum is $M=T^* L T$. On a fixed smooth scalar input $f$, the vector
$$
 Y(v)=T^*U_{hv}^* N U_{hv}T f
$$
obeys
$$
 Y'=(M\times-ih)Y,\qquad Y(0)=T^*NTf .
 \tag{2}
$$
Here the cross product with operator components acts by left multiplication on a column of three functions. The generator is skew-symmetric for the direct sum Hilbert norm, since every component of $M$ is symmetric on smooth functions. This gives a useful stability estimate independent of the size of angular derivatives of the exact solution.

\newpage

## 6. A residual estimate

For a smooth comparison column $Y_{\rm app}$ in (2), the norm of $Y-Y_{\rm app}$ is bounded by its initial norm plus the integral of the norm of
$$
 Y_{\rm app}'-(M\times-ih)Y_{\rm app}
$$
along the time interval, using positive length also for backward propagation. This follows by differentiating the squared error, taking real parts and using skew-symmetry (or first regularizing the norm near zero).

We need an expansion on smooth functions of the form
$$
 M f=M_0 f+hM_1 f+O_f(h^2),
 \qquad Y(0)=y_0+h y_1+O_f(h^2)
$$
in $L^2$. Here $M_0$ is multiplication by a smooth real vector, $M_1$ a differential operator with smooth coefficients of order at most one. Remainders are required uniformly on bounded smooth families, i.e. families bounded in each smooth seminorm. The initial coefficients are smooth and depend continuously on the input in the smooth topology.

Solve the two equations
$$
 \begin{aligned}
 Y_0'&=M_0\times Y_0,& Y_0(0)&=y_0,\\
 Y_1'&=M_0\times Y_1+(M_1\times-i)Y_0,& Y_1(0)&=y_1 .
 \end{aligned}
$$
These are pointwise rotations and a forced rotation. Smoothness and boundedness on compact time intervals follow from the matrix exponential and variation of constants. Inserting $Y_0+hY_1$ in (2) leaves an $O_f(h^2)$ residual uniformly there. Thus the same error holds for the actual vector.

In particular, no derivative of an unknown $L^2$ remainder has been taken: the expansion of $M$ is used only on the smooth comparison functions. This matters when a second kick is applied to a state whose angular derivatives may grow with $1/h$.

\newpage

## 7. Passing through both kicks

For the first free flight the preceding operator is $T=K_{\alpha/h}$. Hence
$$
 M=\alpha N\times z+hL_1,\qquad L_1=-i n\times\nabla .
$$
Initially $Y(0)=N f$. Section 6 gives the first transported coordinate $N^{(1)}_h$ on any smooth input as
$$
 N^{(1)}_h f=n_1 f+hD_1 f+O_f(h^2),
$$
where $n_1$ is the classical direction obtained by rotating $n$ with angular velocity $\alpha n\times z$ for time $s$. The operator $D_1$ has order at most one: the first correction is an integral of smooth matrix products with at most one differentiation of a smooth multiplier times $f$. All bounds hold on bounded smooth families.

The second kick changes the Heisenberg angular momentum to
$$
 M=\alpha N\times z+hL_1+\beta N^{(1)}_h\times z
$$
and leaves the initial Heisenberg coordinate of this segment equal to $N^{(1)}_h$. Both expansions needed in Section 6 are now available. The final direction thus has leading term $n_2$ obtained from $n_1$ by angular velocity $\alpha n\times z+\beta n_1\times z$ for time $t$.

For $0<\theta<\pi$ the vector $n\times z$ points along the negative azimuthal unit vector with magnitude $\sin\theta$. Both rotations take place on the original meridian. Their angle increments agree exactly with Section 3, including after a pole crossing where the signed sine changes sign. Pole initial conditions have measure zero and the vector argument is smooth there too.

In this proof $\alpha,\beta,s,t$ are fixed. The estimates remain uniform for them in compact intervals, by bounded smooth dependence of the comparison solutions.

\newpage

## 8. Consequences for the orientation

Apply the preceding expansion to $f=1$, take the vertical component and pair against the constant. This gives
$$
 \langle\psi_h,Z\psi_h\rangle
 =F(\alpha s,\alpha(s+t),\beta t)+h d+O(h^2).
$$
The expansion holds for either sign of $h$, with the same coefficients. Complex conjugation maps $K_{\gamma/h}$ and $U_{hv}$ to the corresponding operators with $h$ negated. Since the input and $Z$ are real and the expectation is real, it is even in $h$. Subtraction gives $d=0$, proving (1).

Thus achieving a fixed fraction of the classical benchmark does not require a search over all quantum phases: take the classical near-maximizer, a sufficiently large common strength multiplier, and inversely scaled times.

For example consider $v_*=(a,b,c)$ of Section 3. Use
$$
 A=k,\quad B=\frac{kc}{b-a},\quad
 s_{\rm physical}=a/k,\quad t_{\rm physical}=(b-a)/k .
$$
An exploratory finite-basis calculation gives the following values (rounded, not certified):

| $k$ | Orientation | $k^2$ times difference from the classical value |
|---:|---:|---:|
| 6 | 0.94356 | $-1.05$ |
| 12 | 0.96416 | $-1.22$ |
| 24 | 0.97045 | $-1.28$ |
| 48 | 0.97210 | $-1.29$ |
| 96 | 0.97252 | $-1.29$ |

These numbers use slightly rounded controls near $v_*$. They suggest an approach from below along this particular family. No sign conclusion follows from (1); the rigorous quantum examples of Section 20 use different, exactly specified controls.

\newpage

## 9. Pairing initial directions

We now prove the enclosure of $C$. By Section 3 take $a\ge0$. With $x=\cos\theta$ on the upper hemisphere and $r=\sqrt{1-x^2}$, combine the contributions of $\theta$ and $\pi-\theta$. Since
$$
 \sin(\theta-a\sin\theta)=r\cos(ar)-x\sin(ar)
$$
and the sign of $x$ switches on reflection, the result is
$$
 \begin{aligned}
 F&=\int_0^1\sin M\,\cos D\,dx,\\
 M&=r(b+c\cos(ar)),\qquad
 D=\arcsin x-c x\sin(ar).
 \end{aligned}
 \tag{3}
$$
Define the two losses
$$
 E=\int_0^1\cos^2 M\,dx,\qquad H=\int_0^1\sin^2 D\,dx.
$$
In particular $H$ is independent of $b$. Cauchy–Schwarz and the arithmetic-geometric mean give
$$
 |F|\le\sqrt{(1-E)(1-H)}\le1-(E+H)/2.
$$
Hence every triple with $|F|\ge0.97266$ satisfies
$$
 E<0.054,\quad H<0.054,\quad E+H<0.055.
 \tag{4}
$$
Indeed $1-0.97266^2<0.054$ and $2(1-0.97266)<0.055$. We shall certify a score above $0.97266$ independently in Section 18.

First we show $a<64$ by splitting according to $|c|$. We then bound the remaining second-kick parameter, which must be rescaled near $a=0$. The weaker conditions (4) suffice to reach the box of Section 16, where we return to the full objective.

\newpage

## 10. Large first angle, moderate second kick

Assume $a\ge64$ and $|c|\le5$. Expanding the double angle in $H$ gives
$$
 H\ge\frac12-\frac12\int_0^1|1-2x^2|\,dx
       -\left|\int_0^1 x r\sin(2cx\sin(ar))\,dx\right|.
$$
The absolute-value integral of the polynomial is $(2\sqrt2-1)/3$. The oscillatory integral, after changing from $x$ to $r$, becomes
$$
 \int_0^1 r^2\sin(f(r)\sin(ar))\,dr,\qquad f(r)=2c\sqrt{1-r^2}.
$$

Use the primitive
$$
 G(f,u)=-\frac12\int_u^{u+\pi}\sin(f\sin v)\,dv .
$$
By antiperiodicity $G_u=\sin(f\sin u)$; further $|G|\le\pi/2$ and $|G_f|\le1$. Since $G(0,u)=0$, integration by parts bounds the last displayed oscillatory integral in absolute value by
$$
 \frac1a\left(\frac\pi2+\int_0^1 r^2|f'(r)|\,dr\right)
 =\frac1a\left(\frac\pi2+\frac43|c|\right).
$$
The endpoint derivative is integrable. Thus $H>0.066$, contradicting (4). This argument handles small amplitude even if the oscillation rate is arbitrarily large.

The remaining large-$a$ case uses a different test because the preceding error bound grows with $|c|$. For this case we exploit variation of the phase in $x$ rather than cancellation over full periods in $ar$.

\newpage

## 11. Large first angle, large second kick

Let $a\ge64$, $|c|\ge5$, $m=2/5$. On $m\le x<1$ put
$$
 w=\frac{r\cos(ar)}{ca x^2}.
$$
Then $wD'=\cos^2(ar)+e(x)$ with
$$
 |e(x)|\le(1+1/|c|)/(a x^2).
$$
Primes indicate $x$ derivatives. Define $L=1+1.2/(64m^2)$, so $wD'\le L$. Integration by parts, using $D'\sin^2 D=D'/2-(\sin 2D)'/4$, gives
$$
 LH\ge \frac12\int_m^1 wD'\,dx-\tfrac14\operatorname{Var}(w).
$$
The variation includes extending $w$ by zero outside this interval. The decreasing factor $r/x^2$ and the derivative of $\cos(ar)$ yield
$$
 \operatorname{Var}(w)\le
 \frac{2}{|c|a m^2}+\frac{\log(1/m)}{|c|}.
$$
Indeed the oscillatory derivative contributes at most $1/(|c|x)$ in absolute value. Also
$$
 \int_m^1\cos^2(ar)\,dx\ge\frac{1-m}2-\frac1{2am}.
$$
To see this, substitute $r$ in the double-angle term. Its weight $r/\sqrt{1-r^2}$ increases from zero to at most $1/m$, and integration against $\cos(2ar)$ gives the bound.

Consequently
$$
 H\ge\frac1L\left[\frac12
 \left(0.3-\frac1{128m}-\frac{1.8}{64}\right)
 -\frac14\left(\frac{2}{320m^2}+0.2\right)\right]>0.059 ,
$$
where $\log(1/m)<1$. Thus (4) implies $0\le a<64$ without any restriction on the other strengths.

\newpage

## 12. The unbounded second control

Use two panels. On $0\le a\le1$ let $d=ac$ and $f=x\sin(ar)/a$ with continuous extension $xr$ at zero. On $1\le a\le64$ let $d=c$, $f=x\sin(ar)$. In each case $D=\arcsin x-d f$.

**compact.py** proves that (4) requires $|d|<24$. For $|d|\ge24$ put $g=f-(\arcsin x)/d$, so $D=-dg$. Divide each panel into intervals of length $1/8$ and $x$ into 256 equal cells, omitting the last one. For each retained cell $i$, enclose
$$
 f'=\begin{cases}
 r\,\operatorname{sinc}(ar)-(x^2/r)\cos(ar)&\text{first panel},\\
 \sin(ar)-(a x^2/r)\cos(ar)&\text{second panel}.
 \end{cases}
$$
Here $\operatorname{sinc}(t)=\sin(t)/t$. Choose a real constant $w_i$ on the cell, verified to satisfy
$$
 |w_i|\left(\sup|f'|+1/(24\inf r)\right)\le L=1.00000001.
$$
The code chooses a signed clipped reciprocal using Arb. One may take any exact representative enclosed by the computed weight ball, as the tests hold with the enclosure. Extend the step function by zero.

As in Section 11, now using $g'\sin^2(dg)=g'/2-(\sin 2dg)'/(4d)$, we obtain
$$
 LH\ge\frac12\int\!\left(w f'-\frac{|w|}{24r}\right)dx
        -\frac{\operatorname{Var}(w)}{96}.
$$
The omitted cell needs no derivative bound. All 512 lower bounds on $H$ exceed $0.099$. A trial with cutoff two instead of 24 fails the test for a sample panel interval.

\newpage

## 13. Finite scan and elimination of large delays

The integer program **cover.cpp** first applies $H<0.054$ to $|d|\le24$ on the two panels in Section 12. It discards the entire first panel and all of the second except possibly
$$
 1\le a\le4,\qquad 1/2\le c\le2 .
$$
In particular no bound on $b$ is needed yet. This deals with near-cancellation for tiny $a$ even if both original controls become enormous. The implementation and rounding bounds are in Sections 14–15.

Now suppose $|b|\ge32$. As a function of $r$,
$$
 M_r=b+c\cos(ar)-car\sin(ar)
$$
has fixed sign and absolute value between $|b|-10$ and $|b|+10$. On $1/2\le r\le0.95$ the weight $|dx/dr|$ exceeds $0.57$. Substituting the phase and integrating $\cos^2$ gives
$$
 E\ge0.57\frac{0.45(|b|-10)-1}{2(|b|+10)}>0.060.
$$
This again contradicts (4).

On the remaining box **cover.cpp** uses $E+H<0.055$. The surviving region is contained in
$$
 \mathcal B=[2,4]\times[1,5]\times[1/2,2]\quad\text{in }(a,b,c).
$$
Both scans together visit 32,439 boxes, with 73,593,075 cell tests, excluding two preliminary checks on a box near $v_*$ which must not be rejected.

The implications used here are one-way. The program stops subdividing when a parameter box is wholly inside the region handed off to the next step. Otherwise it must establish a loss bound or split exactly. An unresolved box below the allowed subdivision size raises a failure. Thus the count of boxes does not enter the mathematical error budget.

\newpage

## 14. Auditing the integer trigonometry

All fixed-point values use scale $S=2^{24}$ and one unit below means $1/S$. Products divided by $S$ truncate toward zero; nonnegative radius products use upward rounding. Square roots used for sample radii are verified by integer squaring. The scan was also run with undefined-behavior checks. Use the supplied build with integer overflow checks and assertions enabled.

The argument to **trig** is bounded by 65 in absolute value. Reduce by an integer multiple of $\pi/2$ using
$$
 27633741218861<2^{43}\pi<27633741218862
$$
(checked in **compact.py**), with the approximation at scale $2^{44}$ for the quarter turn. The multiplier has magnitude at most 42. The reduced argument is checked to be less than one in magnitude, with error below two units including division by $2^{20}$ to return to the main scale.

For $|u|\le1$, the routines for $\sin(u)/u$ and $\cos u$ use the even Taylor polynomials through degree twelve. Each backwards recurrence has the form
$$
 T\longleftarrow 1-\frac{u^2 T}{n(n-1)}
$$
with odd or even $n$ as appropriate. All exact and fixed-point intermediate values lie in $[0,1]$. The stored square errs by at most one unit; a product and a division each lose at most one. An incoming error is multiplied by at most $1/2$, so the accumulated error is at most six units plus less than one for Taylor truncation. Multiplication by $u$ for sine costs at most one further unit.

These bounds, the reduction error, and the one-Lipschitz property of sine and cosine give comfortably less than 24 units for either component. The separate sinc routine on the first panel also meets this bound. Signed argument reduction uses the corresponding quadrant, so the same errors hold for both signs.

\newpage

## 15. Auditing the box enclosures

Use $a,d,b$ for box centers and $A,D_0,B$ for radii. On an integration cell let $x,r$ be the center sample and stored radius coordinate, with errors at most $h,g$. The radius error uses monotonicity and both rounded endpoints plus one unit. Write $u=1/S$.

For the second panel an enclosure of the change in $ar$ before fixed-point roundoff is $T=A(r+g)+ag$. Thus for $f=x\sin(ar)$ and $j=r\cos(ar)$ the code uses
$$
 \Delta f=h+xT+48u,\qquad
 \Delta j=g+rT+48u.
$$
For the first panel $\sin(ar)/a=\int_0^r\cos(at)\,dt$ has derivatives bounded by one in both variables. Replace $T$ by $g+A$ in $\Delta f$, evaluating the center as $xr\operatorname{sinc}(ar)$. Section 14 and the Lipschitz bounds absorb all center errors in the 48 units.

The error in $df$ before the last product rounding is at most
$$
 Z=D_0(|f|+\Delta f)+|d|\Delta f
$$
with stored $f$. For $H$ use $\sin D=x\cos(df)-r\sin(df)$. Subtract $h+g+Z+80u$ from the absolute computed value, clipping at zero. The exact pair $(x_{\rm true},r_{\rm true})$ has norm one, so the phase costs only $Z$, and 80 units cover both trig errors and products.

For $E$ use $\cos(br+dj)$ with error
$$
 B(r+g)+|b|g+D_0(|j|+\Delta j)+|d|\Delta j+48u .
$$
Squaring the nonnegative lower bounds with downward truncation and averaging gives valid loss bounds. Only nonnegative terms remain if the loop stops early. All meshes are dyadic and bisections check divisibility.

\newpage

## 16. From an integral to a positive finite sum

On $\mathcal B$ approximate the original integral, not the paired expression, by 128-point Gauss–Legendre quadrature in the angle. With nodes $v_j$ and weights $w_j$ on $[-1,1]$, set
$$
 \begin{aligned}
 \theta_j&=\pi(1+v_j)/2,\quad r_j=\sin\theta_j,\quad W_j=\pi w_j r_j/4,\\
 \phi_j&=\theta_j-b r_j-c\sin(\theta_j-a r_j),\\
 G&=\sum W_j\cos\phi_j.
 \end{aligned}
$$
The weights are positive, with sum below $1.001$ as also checked by **peak.py**. We claim $|F-G|<10^{-22}$ throughout this box.

For complex $v$ on the Bernstein ellipse $v=(z+z^{-1})/2$, $|z|=\rho=1.35$, the absolute imaginary part of $\theta$ is bounded by
$$
 u=\pi(\rho-\rho^{-1})/4<0.479,\qquad \sinh u<0.5 .
$$
Thus the absolute imaginary part of the final angle is at most
$$
 u+5\sinh u+2\sinh(u+4\sinh u)<15 .
$$
The full integrand including $\pi\sin\theta/4$ has modulus below $e^{17}$. The Chebyshev coefficient of degree $k$ is bounded by $2e^{17}\rho^{-k}$ by the Laurent coefficient bound on the same circle.

The rule integrates through degree 255 exactly. Both the integral and the quadrature have norm two on continuous functions with the uniform norm. Bounding their difference on the omitted series gives
$$
 |F-G|\le8e^{17}\rho^{-256}/(1-\rho^{-1})<10^{-22}.
$$
Only the values need this approximation. All differential tests below are on the finite sum $G$ itself.

\newpage

## 17. Excluding boxes away from the peak

The last certificate uses the closed box $\mathcal B$ of Section 13. At a center $(a,b,c)$ with half-widths $(u,j,k)$ set
$$
 m=(c+k)u+j+k .
$$
On a line from the center to any point of the box, parametrized by $0\le t\le1$, each phase has
$$
 |\phi'|\le m,\qquad
 |\phi''|\le(c+k)u^2+2ku .
$$
This follows by differentiating Section 16 with $|r_i|\le1$. Taylor's formula and positivity of the weights give the box bound
$$
 \begin{aligned}
 |F|\le {}&|G|+|G_a|u+|G_b|j+|G_c|k\\
          &+0.501\left(m^2+(c+k)u^2+2ku\right)+10^{-22}.
 \end{aligned}
$$
The values and derivatives here are evaluated only at the center using Arb. For example with $Y=\theta-a\sin\theta$ and $r=\sin\theta$ the phase gradient is
$$
 (cr\cos Y,-r,-\sin Y).
$$

The code **peak.py** stops if the entire box lies within coordinate distance $1/4096$ of $v_*$ or if the score bound is strictly below $0.97266306581277167$, a score beaten in the next section. Otherwise it bisects. It may skip the score test on large boxes and bisect immediately. The centers and half-widths are exactly representable dyadic numbers; the stopping depth guard ensures this. There are 46,481 box visits.

Using the *lower* benchmark in the exclusion test is important for locating the maximizers. A test against only the upper endpoint would not rule out a larger score elsewhere still lying between the endpoints.

\newpage

## 18. A local upper bound and a witness

At $v_*$, **peak.py** evaluates the value, gradient and Hessian of $G$ with ball arithmetic. It finds
$$
 \begin{aligned}
 G(v_*)&=0.97266306581277167426\ldots,\\
 \|\nabla G(v_*)\|_1&<10^{-11},\qquad -G''(v_*)>0.04\,\mathrm{Id}.
 \end{aligned}
$$
The matrix test checks all three leading principal minors after subtracting $0.04\,\mathrm{Id}$. The only nonzero second derivatives of the phase are $\phi_{aa}=cr^2\sin Y$ and $\phi_{ac}=\phi_{ca}=r\cos Y$.

For unit directions the first, second and third derivatives of a phase on $\mathcal B$ are bounded in absolute value by $\sqrt6,3,5$, respectively. For the first use the gradient, and for the others differentiate the product of $c$ and the sine, with $c\le2$. Hence each third directional derivative of $G$ is bounded by
$$
 1.001\left(6\sqrt6+9\sqrt6+5\right)<44 .
$$
On any radial segment from $v_*$ of length at most $\sqrt3/4096$ inside the box, the second derivative along its unit direction thus remains below $-0.02$. Also $G$ stays positive by the gradient bound $1.001\sqrt6<3$ throughout.

The gain above $G(v_*)$ is at most $\max_{t\ge0}(10^{-11}t-0.01t^2)<10^{-20}$. Adding the quadrature error gives the claimed upper endpoint. Subtracting that error from $G(v_*)$ gives the lower witness. Sections 9–17 exclude all competitors outside this neighborhood after reflection. The maximum is attained by continuity on the compact box. This proves Section 3.

\newpage

## 19. Reproduction and cross-checks

For the classical bound the three required programs are **compact.py**, **cover.cpp** and **peak.py**. The guide lists dependencies and build commands. Run with assertions enabled. They certify different parts of the proof; the last program alone does not cover unbounded controls.

We made the following checks in addition to the enclosure:

- Starting from the force law, pairing initial directions leads to (3). Independent 60-digit quadratures of the original integral in $\theta$ and the paired one in $x$ at $v_*$ both gave $0.9726630658127716742630971040165\ldots$.
- A preliminary double-precision optimization in $x$ suggested a value near $0.97266306581273$. An attempted upper endpoint ending in $274$ at that precision was rejected by the center test. The final comparison uses the enclosure in Section 18, not the exploratory digits.
- The tests for $|d|\ge24$ also check a deliberately insufficient cutoff on one subinterval. The integer scan requires that a box near the witness not be rejected using either loss bound.
- The final subdivision uses $|G|$, so negative orientation is covered independently of the reflection used to reduce to $a\ge0$. The derivative bound within the small ball concerns the radial direction only; no claim of uniqueness of the optimizer of the integral follows from it here.

A proposed quantum counterexample with exact controls is particularly easy to test if its score lies above the upper endpoint. The classical certification uses fixed positive margins, but a proof of quantum equality would need the actual threshold $C$. A bound $Q<0.972664$ alone would not decide the question.

\newpage

## 20. A finite quantum certificate

Axial symmetry is preserved. In the Legendre basis $P_j(\cos\theta)$ the initial vector is $P_0$ and $\|P_j\|^2=1/(2j+1)$. Multiplication by $Z$ uses
$$
 ZP_j=\frac{(j+1)P_{j+1}+jP_{j-1}}{2j+1}
$$
with the lower term omitted for zero. Thus applying a polynomial of degree $m$ in $Z$ to a finite expansion produces another finite expansion, with degree increased by at most $m$.

For a kick strength $A$, replace $K_A$ by its Taylor polynomial through order $m$. The operator norm error is at most
$$
 \frac{|A|^{m+1}}{(m+1)!}
$$
by the integral remainder on the real axis and $|Z|\le1$. This needs no exponential prefactor, because the exact exponential along the integration path has modulus one. Each free wait acts exactly by diagonal phases in this same basis.

Let $e,f$ bound the errors of the two kick operators. The final vector error is at most
$$
 \delta=e+(1+e)f
$$
using unitarity and the first polynomial's norm bound. Hence the error in orientation expectation is at most $(2+\delta)\delta$ by the triangle inequality. Use the finite polynomial state without renormalization.

**quantum.py** carries all these operations out with Arb complex balls and real balls, choosing both error bounds below $10^{-30}$. It keeps every degree generated by either polynomial. In particular this is not evolution after imposing a hard wall on the rotational quantum number. Large intermediate Taylor terms motivate the use of high precision even when the final score has only a few digits of interest.

\newpage

## 21. Specific controls

The following waits are in the units of Section 2, with a full revival at $2\pi$. All decimal inputs are treated as exact. The reported expectations are rounded; the program gives ball enclosures.

**Published parameters.** Dion, Keller and Atabek [1, Section III B and Fig. 2] give kicks $0.9741$ and $3.2930$, separated by $0.2419$ revival periods, with maximum shown at $0.3042$ periods from the first. Taking
$$
 (s,t)=2\pi(0.2419,0.0623)
$$
gives a certified expectation $0.9077625330974\ldots$ at those rounded controls. This agrees with the reported $0.9078$. The $0.9886$ in the same paper refers to the target projection objective, not this mean.

**A moderate pair.** The controls
$$
 (A,B,s,t)=(0.991133251,53.9541185,1.71420024,0.0257180531)
$$
give $0.9667588626500\ldots$ with polynomial orders 28 and 202.

**A stronger pair.** At
$$
 (A,B,s,t)=(25,249,0.1074,0.0056)
$$
orders 118 and 738 give $0.9703662690612966\ldots$. Separately diagonalizing the truncated tridiagonal coordinate operator in an orthonormal Legendre basis, with 352 and 480 levels, reproduces this value to better than $10^{-13}$ in both cases. The mathematical enclosure uses the polynomial calculation, not agreement of truncations.

The controls need not maximize the degree of orientation at fixed total strength, and the time of observation is chosen freely. None of these finite witnesses exceeds the classical supremum.

\newpage

## 22. Status and sources

[1] C. M. Dion, A. Keller and O. Atabek, [Optimally controlled field-free orientation of the kicked molecule](https://arxiv.org/abs/physics/0505060v2), [Phys. Rev. A 72, 023402](https://doi.org/10.1103/PhysRevA.72.023402). Equations (3)–(5) give the ideal operators in revival units. The optimization balances orientation and persistence via a finite-dimensional target.

[2] J. Ortigoso, [Unphysical artifacts are responsible for molecular orientation with half-cycle pulses](https://arxiv.org/abs/1205.2510v1). A qualification about interpreting the kick as a propagating pulse.

[3] [Reaching optimally oriented molecular states by laser kicks](https://arxiv.org/abs/quant-ph/0310099). Pulse trains preparing selected states involve a different control resource.

[4] [Enhanced molecular orientation induced by molecular anti-alignment](https://arxiv.org/abs/physics/0606230). The anti-alignment interaction differs from two pure dipole kicks.

[5] [Orientation and alignment echoes](https://arxiv.org/abs/1502.00019). Classical impulsive maps and echo effects motivate considering a wide range of waits. A planar angular ensemble and a uniform spherical ensemble do not have the same averaging measure.

We found no resolution of the unrestricted two-dipole-kick comparison. The question is newly posed here. An equality proof must control all quantum phases, including long waits near fractional revivals, disparate strengths and sequences with near-cancellation. The strong-kick convergence argument only treats bounded scaled controls. A negative answer needs just one strict advantage: because finite controls give continuous expectations, a strict advantage can also be witnessed by rational controls with sufficiently accurate enclosures.
