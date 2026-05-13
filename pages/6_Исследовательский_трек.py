import streamlit as st
import base64

menu = st.sidebar.radio(
    '***',
    (
        "Модель Навье-Стокса"
    )
)

def load_gif(gif_path):
    try:
        with open(gif_path, "rb") as file_:
            contents = file_.read()
            data_url = base64.b64encode(contents).decode("utf-8")
            return st.markdown(
                f'<img src="data:image/gif;base64,{data_url}" width="100%">',
                unsafe_allow_html=True,
            )
    except FileNotFoundError:
        st.error(f"Файл {gif_path} не найден!")
    except Exception as e:
        st.error(f"Ошибка загрузки GIF: {str(e)}")

if menu == "Модель Навье-Стокса":
    r"""
    ##### Модель Навье-Стокса 
    
    Уравнения Навье-Стокса для несжимаемой жидкости:
 

    $\begin{aligned}\frac{\partial{u}}{\partial t} + ({u} \cdot \nabla) {u} = 
    -\frac{1}{\rho} \nabla p + \nu \nabla^2 {u}\end{aligned}$ 
  
    
     $\begin{aligned}\nabla \cdot {u} = 0
    \end{aligned}$
    
    где:
    
    ${u} - $вектор скорости
    
    $p - $ давление
    
    $\rho - $ плотность жидкости
    
    $\nu - $ кинематическая вязкость
    
    **Масштабирование:**
    
    Для обобщения результатов введем безразмерные переменные:
    
    - пространственные координаты: $\bar{x} = x / H$, $\bar{y} = y / H$
    - скорость: $\bar{{u}} = {u} / U$
    - время: $\bar{t} = H^2 / \nu$
    - давление: $\bar{p} = p H / (\mu U)$
    
    где $U -$ характерная скорость на входе, $H -$ пространственный масштаб
    
    После масштабирования уравнения принимают вид:
    
     $\begin{aligned}\frac{\partial \bar{{u}}}{\partial \bar{t}} + {\operatorname{Re}}(\bar{{u}} \cdot \nabla) \bar{{u}} = 
    -\nabla \bar{p} + \nabla^2 \bar{{u}}\end{aligned}$
    
    $\begin{aligned}\nabla \cdot \bar{{u}} = 0\end{aligned}$
    
    где $\operatorname{Re} = \frac{\rho U L}{\mu}$ — число Рейнольдса, $\mu -$ динамическая вязкость, $\nu = \mu / \rho$.
    
    """
